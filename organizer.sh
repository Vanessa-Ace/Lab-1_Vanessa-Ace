#!/usr/bin/env bash
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
mkdir -p archive

for f in *.csv; do
    [ -e "$f" ] || { echo "NO CSV files found."; exit 0; }
    mv "$f" "archive/${f%.csv}_$TIMESTAMP.csv"
done

echo "Done!"

