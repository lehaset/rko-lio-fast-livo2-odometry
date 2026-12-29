#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
test -f datasets/corridor.bag
test -f datasets/corridor_tum.txt
if [ -e datasets/corridor_humble_fixed ]; then
  echo 'Destination already exists; refusing overwrite.' >&2
  exit 1
fi
rosbags-convert --src datasets/corridor.bag --dst datasets/corridor_humble_fixed \
  --dst-storage mcap --dst-version 8 --include-topic /imu_raw /points_raw
ros2 bag info datasets/corridor_humble_fixed
