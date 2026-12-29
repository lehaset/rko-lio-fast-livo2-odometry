"""Independent ATE and custom segment-RPE audit (requires numpy/scipy)."""
import sys
import numpy as np
from scipy.spatial.transform import Rotation

ref, est = (np.loadtxt(p) for p in sys.argv[1:3])
i = np.clip(np.searchsorted(est[:, 0], ref[:, 0]), 1, len(est) - 1)
i = np.where(abs(est[i, 0] - ref[:, 0]) < abs(est[i - 1, 0] - ref[:, 0]), i, i - 1)
dt = abs(est[i, 0] - ref[:, 0])
if np.max(dt) > 0.05:
    raise ValueError("This audit requires all reference timestamps to match within 50 ms")
e = est[i]
X, Y = e[:, 1:4], ref[:, 1:4]
X0, Y0 = X - X.mean(0), Y - Y.mean(0)
U, _, Vt = np.linalg.svd(Y0.T @ X0)
D = np.eye(3)
D[-1, -1] = np.linalg.det(U @ Vt)
R = U @ D @ Vt
err = np.linalg.norm(X0 @ R.T - Y0, axis=1)
dist = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Y, axis=0), axis=1))]
G = Rotation.from_quat(ref[:, 4:8]).as_matrix()
E = Rotation.from_quat(e[:, 4:8]).as_matrix()
print(f"Matched: {len(i)}; max timestamp difference: {dt.max():.6f} s")
print(f"Path length: {dist[-1]:.6f} m; ATE RMSE: {np.sqrt(np.mean(err**2)):.9f} m")
all_err = []
for L in [1, 2, 5, 10, 20, 50, 100]:
    a = np.arange(0, len(ref), 10)
    b = np.searchsorted(dist, dist[a] + L, side="right")
    ok = b < len(ref)
    a, b = a[ok], b[ok]
    gt = np.einsum("nji,nj->ni", G[a], Y[b] - Y[a])
    et = np.einsum("nji,nj->ni", E[a], X[b] - X[a])
    errs = 100 * np.linalg.norm(gt - et, axis=1) / L
    all_err.extend(errs)
    print(f"{L:3d} m: {errs.mean():.4f}% ({len(errs)} segments)")
print(f"Pooled RPE: {np.mean(all_err):.4f}%")
