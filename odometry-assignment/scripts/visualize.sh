#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$0")/.."
source /opt/ros/humble/setup.bash
mkdir -p logs
ros2 launch rko_lio odometry.launch.py \
 config_file:="$PWD/config/leg_kilo.yaml" mode:=offline \
 bag_path:="$PWD/datasets/corridor_humble_fixed" autodetect:=false \
 imu_topic:=/imu_raw lidar_topic:=/points_raw imu_frame:=imu_link \
 lidar_frame:=velodyne base_frame:=velodyne deskew:=true \
 rviz:=true publish_local_map:=true publish_deskewed_scan:=true dump_results:=false \
 2>&1 | tee "logs/visualization_$(date +%Y%m%d_%H%M%S).log"
