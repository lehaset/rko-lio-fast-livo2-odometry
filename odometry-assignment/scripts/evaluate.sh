#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [ "$#" -lt 2 ]; then
    echo "Usage: $0 trajectory.txt label [output_dir]" >&2
    exit 2
fi
estimate="$1"
label="$2"
out="${3:-results/evaluation_new}"
ref=datasets/corridor_tum.txt
mkdir -p "$out"
export MPLBACKEND=Agg
evo_ape tum "$ref" "$estimate" --align --pose_relation trans_part --t_max_diff 0.05 \
  --plot_mode xy --save_plot "$out/${label}_ate.png" --save_results "$out/${label}_ate.zip" --verbose
evo_rpe tum "$ref" "$estimate" --align --pose_relation trans_part --delta 10 --delta_unit m \
  --all_pairs --pairs_from_reference --t_max_diff 0.05 --plot_mode xy \
  --save_plot "$out/${label}_rpe.png" --save_results "$out/${label}_rpe.zip" --verbose
python scripts/segment_rpe.py "$ref" "$estimate" | tee "$out/${label}_percentage_rpe.txt"
