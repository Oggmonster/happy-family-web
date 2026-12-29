#!/usr/bin/env bash
# tools/clip.sh in.mp4 name [start] [seconds]: a film from the game (1920x1080) becomes a silent clip for the site, two pixels a dot.
set -e
out="$(dirname "$0")/../public/video"; mkdir -p "$out"
ffmpeg -v error -y ${3:+-ss $3} ${4:+-t $4} -i "$1" -an -vf "scale=640:360:flags=neighbor,scale=1280:720:flags=neighbor,fps=30" \
  -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart "$out/$2.mp4"
ls -la "$out/$2.mp4" | awk '{print $5/1e6 " MB", $9}'
