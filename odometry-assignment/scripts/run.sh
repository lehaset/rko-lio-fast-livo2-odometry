#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$0")/.."
source /opt/ros/humble/setup.bash
case "${1:-baseline}" in
  baseline) deskew=true; label=baseline;;
  no_deskew) deskew=false; label=no_deskew;;
  *) echo "Usage: $0 baseline|no_deskew" >&2; exit 2;;
esac
mkdir -p logs results
ros2 launch rko_lio odometry.launch.py \
  config_file:="$PWD/config/leg_kilo.yaml" mode:=offline \
  bag_path:="$PWD/datasets/corridor_humble_fixed" autodetect:=false \
  imu_topic:=/imu_raw lidar_topic:=/points_raw imu_frame:=imu_link \
  lidar_frame:=velodyne base_frame:=velodyne rviz:=false deskew:="$deskew" \
  dump_results:=true results_dir:="$PWD/results" run_name:="$label" \
  2>&1 | tee "logs/${label}_$(date +%Y%m%d_%H%M%S).log"
