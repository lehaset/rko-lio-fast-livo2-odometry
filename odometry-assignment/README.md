# Combination 12 — LiDAR/inertial odometry experiment

RKO-LIO (deskew on/off) on the Leg-KILO **corridor** sequence; FAST-LIVO2 is covered by literature comparison in the accompanying report, not a local run. This is a reproducibility package assembled from the student's uploaded experiment artifacts and console output. No raw bag is redistributed.

## Environment and inputs

Observed: Ubuntu 22.04 (WSL 2), ROS 2 Humble, RKO-LIO binary installed under /opt/ros/humble, MCAP storage plugin, Python virtual environment with rosbags/evo. Intel Core i7-8650U (4 cores/8 threads), 11 GiB WSL RAM; WSL reports a Microsoft virtual 3D controller, physical GPU identity unverified. RKO-LIO apt build 0.4.2-1jammy.20261110.130612; evo 1.38.0, rosbags 0.11.11, NumPy 2.2.6. See evidence/system_info.txt and evidence/system_kernel.txt.

1. Source ROS: `source /opt/ros/humble/setup.bash`
2. Confirm package availability with `ros2 pkg prefix rko_lio` and `ros2 pkg prefix rosbag2_storage_mcap`. Install matching Humble packages from your configured repositories if absent.
3. Download `corridor.bag` and `corridor_tum.txt` from the [Leg-KILO author dataset](https://github.com/ouguangjun/legkilo-dataset) ([data folder](https://drive.google.com/drive/folders/1Egpj7FngTTPCeQDEzlbiK3iesPPZtqiM?usp=drive_link)); place both under `datasets/`.
4. Create a Python venv: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`. The three direct dependency versions are pinned; transitive dependencies are not locked.
5. Convert: `bash scripts/prepare.sh`. Expected 226,460 records, 4421 point clouds and 222,039 IMU records, 445.906 s. MCAP metadata version 8 is required for the Humble setup used here.
6. Deactivate venv (if active), run `bash scripts/run.sh baseline` and `bash scripts/run.sh no_deskew`. RKO-LIO automatically increments output folders; use the **new** actual paths when evaluating. Included original results use index 0.
7. Activate evaluation venv: `source .venv/bin/activate`. For original results, evaluate with:
   ```bash
   bash scripts/evaluate.sh results/baseline_0/baseline_tum_0.txt baseline
   bash scripts/evaluate.sh results/no_deskew_0/no_deskew_tum_0.txt no_deskew
   ```
   New outputs default to `results/evaluation_new/`, preserving the uploaded plots and ZIPs.

## Results (observed)

| Metric | Deskew on | Deskew off |
|---|---:|---:|
| ATE RMSE, m (SE(3) aligned) | 0.218856 | 0.220702 |
| 10 m RPE RMSE, m | 0.150526 | 0.195327 |
| Custom pooled translational RPE, % | 2.8495 | 3.3957 |
| ICP mean ms | 6.81 | 9.02 |
| Wall time s | 50.4265 | 54.0468 |

4376/4376 reference poses matched at 50 ms, path length 288.52 m, 4421 estimated poses per run. RPE metres uses evo all reference-based pairs; percentage RPE uses the included separate stride-10 segment algorithm. Do not compare these as identical metrics. The paper's Corridor 0.22 m ATE, 1.51% RPE is a reference comparison, with exact percentage protocol equivalence unverified.

## Visualization and recording

`evidence/rviz_pointcloud.png` is the student's RViz screenshot. It shows point-cloud geometry but not a clearly identifiable trajectory or RViz controls. Run `bash scripts/visualize.sh` with WSLg enabled to replay offline with RViz (same configuration recorded in logs/visualization.log, completed in 77.2094 s). Before launch, start screen capture on Windows. In RViz use Fixed Frame odom; show PointCloud2 local map and deskewed scan and Odometry /rko_lio/odom (set Keep high enough to retain pose history; use Position Tolerance as appropriate). Save a full-window screenshot and recording. The existing cropped screenshot and visualization log are confirmed; the full-window trajectory screenshot and recording were not supplied.

## Troubleshooting

- Windows host disk exhaustion made WSL read-only despite apparently large virtual ext4 free space. Free host storage and restart WSL; confirm writes before conversion.
- If conversion executable not found, activate the Python virtual environment.
- If Humble cannot parse MCAP metadata, use destination version 8.
- Ensure MCAP plugin is installed and ROS Humble setup sourced; do not ignore a failed offline launch.
- Bag record timestamps differ from sensor headers. Ground truth aligns with sensor-header clock; do not shift based on rosbag start time.
- IMU overlap is documented by dataset author; logged short-delta warning was nonfatal. Post-export ROS shutdown errors did not prevent output creation.

## Provenance and submission

Config from [RKO-LIO author repository](https://github.com/PRBonn/rko_lio/blob/master/config/leg_kilo.yaml). The trajectory files, config dumps, original graphs, evo bundles, and custom segment script are from the uploaded archive. The original logs and extracted bag metadata are supplied by the student. The raw bag and third-party reference trajectory are not redistributed; obtain them from the dataset authors. A separate full-window screenshot/recording is still required. Before publication, review the logs for personal paths and decide repository visibility. Paper table/page references refer to the author preprints, not necessarily IEEE pagination.

- RKO-LIO: https://arxiv.org/abs/2509.06593
- FAST-LIVO2: https://arxiv.org/abs/2408.14035
- Leg-KILO: https://github.com/ouguangjun/legkilo-dataset
- evo: https://github.com/MichaelGrupp/evo

For the independent ATE / segment audit with the separately downloaded ground truth:

```bash
python scripts/verify_ate_segments.py datasets/corridor_tum.txt results/baseline_0/baseline_tum_0.txt
python scripts/verify_ate_segments.py datasets/corridor_tum.txt results/no_deskew_0/no_deskew_tum_0.txt
python scripts/plot_comparison.py
```

The audit has already been run against the student's uploaded reference and estimated trajectories; it reproduces ATE RMSE and custom segment RPE. The original ROS commands were run on the student's computer; wrapper scripts have been syntax-checked here and are not independently executed on ROS in this workspace.

### Publish the repository

Extract the archive, open the extracted root with README.md, and create an empty GitHub or GitLab repository. Review the files for personal paths before making them public. In a terminal at the extracted root:

```bash
git init
git add .
git commit -m "Add odometry experiment, configuration and evaluation evidence"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

Use the actual remote URL, then add the repository link to the report submission. Do not commit the ROS bag or separately downloaded reference data.
