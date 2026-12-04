#!/bin/sh
# A teljes PDF újraépítése a repó gyökeréből: sh tools/build.sh
# 1. az UI-vázlatok SVG-i (img/wf_*.svg) a tools/wfsvg.py-ból
# 2. task_collection.md -> task_collection.pdf (tools/pdf/build_collection.sh)
set -e
cd "$(dirname "$0")/.."
python3 tools/wfsvg.py img
sh tools/pdf/build_collection.sh task_collection.md \
  "Windows Forms feladatgyűjtemény" "GUI · .NET 10" "Windows Forms feladatgyűjtemény"
echo "kész: task_collection.pdf"
