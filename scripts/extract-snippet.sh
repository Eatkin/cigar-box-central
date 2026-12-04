#!/usr/bin/env bash
#
# Extract a short, web-ready clip from a source video for use on the site,
# cropped to a centred window so we can frame the 'action'.
# Source metadata (phones embed GPS location) is stripped from the output.
#
# Usage: extract-snippet.sh [-w width] [-H height] [-x x-offset] [-y y-offset] [-z zoom] <start> <end> <input> <output>
#   start/end:  ffmpeg time positions, e.g. 00:01:23 or 83
#   -w width:   crop width in px, before zoom (default: 600)
#   -H height:  crop height in px, before zoom (default: 800)
#   -x offset:  shove the crop window horizontally in px;
#               negative moves the framed action left, positive right (default: 0)
#   -y offset:  shove the crop window vertically in px;
#               negative moves the framed action up, positive down (default: -100)
#   -z zoom:    zoom multiplier; captures a smaller region of the source
#               then rescales it back up to -w x -H, so output dimensions
#               always match -w x -H regardless of zoom (default: 1)
#
# Examples:
#   scripts/extract-snippet.sh 00:01:23 00:01:27 raw/end-box-turns.mp4 static/video/end-box-turns/quarter-turn.mp4
#   scripts/extract-snippet.sh -w 600 -H 800 -y -100 -z 1.5 00:01:23 00:01:27 raw/demo.mp4 out.mp4

set -euo pipefail

crop_width=600
crop_height=400
x_offset=0
y_offset=-760
zoom=1

while getopts ":w:H:x:y:z:" opt; do
  case "$opt" in
    w) crop_width="$OPTARG" ;;
    H) crop_height="$OPTARG" ;;
    x) x_offset="$OPTARG" ;;
    y) y_offset="$OPTARG" ;;
    z) zoom="$OPTARG" ;;
    \?) echo "Unknown option: -$OPTARG" >&2; exit 1 ;;
    :) echo "Option -$OPTARG requires an argument" >&2; exit 1 ;;
  esac
done
shift $((OPTIND - 1))

if [[ $# -ne 4 ]]; then
  echo "Usage: $(basename "$0") [-w width] [-H height] [-x x-offset] [-y y-offset] [-z zoom] <start> <end> <input> <output>" >&2
  exit 1
fi

start="$1"
end="$2"
input="$3"
output="$4"

if [[ ! -f "$input" ]]; then
  echo "Input file not found: $input" >&2
  exit 1
fi

mkdir -p "$(dirname "$output")"

crop="crop=trunc(${crop_width}/(${zoom})):trunc(${crop_height}/(${zoom})):(in_w-out_w)/2-(${x_offset}):(in_h-out_h)/2-(${y_offset})"
scale="scale=trunc(${crop_width}/2)*2:trunc(${crop_height}/2)*2"
vf="${crop},${scale}"

ffmpeg -y -ss "$start" -to "$end" -i "$input" \
  -c:v libx264 -crf 20 -preset slow \
  -vf "$vf" \
  -an \
  -map_metadata -1 \
  -movflags +faststart \
  "$output"
