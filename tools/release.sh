#!/bin/sh
# A kiadás letölthető fájljai a release mappába: a PDF és a feladatok adatfájljai egy zipben.
# használat: sh tools/release.sh 0.9.1
# A PDF adatfájl-linkjei a kiadás címkéjére (v<verzió>) mutatnak.
# A zip a legutóbbi commit data mappájából készül (git archive).
set -e
cd "$(dirname "$0")/.."
V="$1"
if [ -z "$V" ]; then echo "használat: sh tools/release.sh <verzió, például 0.9.1>"; exit 1; fi
NOTES_REF="v$V" sh tools/build.sh
mkdir -p release
cp task_collection.pdf "release/WinFormsTaskCollection2026ByJZv$V.pdf"
git archive --format=zip -o "release/WinFormsTaskCollectionFiles2026ByJZv$V.zip" HEAD data
ls -l release
