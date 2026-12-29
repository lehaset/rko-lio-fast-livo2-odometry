import sys
import numpy as np
from evo.tools import file_interface
from evo.core import sync

ref = file_interface.read_tum_trajectory_file(sys.argv[1])
est = file_interface.read_tum_trajectory_file(sys.argv[2])

ref, est = sync.associate_trajectories(
    ref, est, max_diff=0.05
)

G = ref.poses_se3
E = est.poses_se3

dist = np.concatenate((
    [0.0],
    np.cumsum(np.linalg.norm(
        np.diff(ref.positions_xyz, axis=0), axis=1
    ))
))

lengths = [1, 2, 5, 10, 20, 50, 100]
all_errors = []

print("Matched poses:", len(G))
print("Reference path length:", round(dist[-1], 3), "m")

for length in lengths:
    errors = []

    for i in range(0, len(G), 10):
        j = np.searchsorted(dist, dist[i] + length, side="right")
        if j >= len(G):
            continue

        gt_delta = np.linalg.inv(G[i]) @ G[j]
        est_delta = np.linalg.inv(E[i]) @ E[j]

        error = np.linalg.inv(est_delta) @ gt_delta
        translation_error = np.linalg.norm(error[:3, 3])

        errors.append(100 * translation_error / length)

    if errors:
        all_errors.extend(errors)
        print(f"{length:3d} m: {np.mean(errors):.4f}% "
              f"({len(errors)} segments)")

if all_errors:
    print(f"Overall translational RPE: {np.mean(all_errors):.4f}%")
else:
    print("No valid segments")
