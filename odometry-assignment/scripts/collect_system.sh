#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
mkdir -p evidence
{
  echo '== date =='; date -Iseconds
  echo '== OS =='; cat /etc/os-release; uname -a
  echo '== CPU =='; lscpu
  echo '== RAM =='; free -h
  echo '== GPU =='; if command -v nvidia-smi >/dev/null; then nvidia-smi; elif command -v lspci >/dev/null; then lspci | grep -Ei 'vga|3d|display' || true; fi
  echo '== ROS / packages =='; echo "${ROS_DISTRO:-not sourced}"
  dpkg-query -W 'ros-humble-rko-lio' 'ros-humble-rosbag2-storage-mcap' 2>/dev/null || true
  echo '== Python packages =='; python -m pip show evo rosbags numpy || true
  echo '== bag =='; ros2 bag info datasets/corridor_humble_fixed || true
} | tee evidence/system_info.txt
