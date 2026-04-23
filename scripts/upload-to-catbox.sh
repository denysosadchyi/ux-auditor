#!/usr/bin/env bash
# Upload images to catbox.moe (anonymous, permanent, no account) and print
# a filename => URL map.
#
# Usage:
#   bash scripts/upload-to-catbox.sh screenshots/*.png
#   bash scripts/upload-to-catbox.sh screenshots/01.png screenshots/02.png
#
# Notes from PLAYBOOK §11b / feedback_image_hosting memory:
#   - Catbox can SILENTLY serve 0-byte files. Always `curl -I` the returned URL
#     and confirm Content-Length > 0 before relying on the link.
#   - Fallbacks: uguu.se (48h), tmpfiles.org (60min).
set -euo pipefail

if [[ $# -eq 0 ]]; then
  echo "usage: $0 <file> [<file> ...]" >&2
  exit 2
fi

for f in "$@"; do
  if [[ ! -f "$f" ]]; then
    echo "!! missing: $f" >&2
    continue
  fi
  url=$(curl -sS -F "reqtype=fileupload" -F "fileToUpload=@${f}" https://catbox.moe/user/api.php)
  size=$(curl -sIL "$url" | awk 'BEGIN{IGNORECASE=1} /^content-length:/ {print $2}' | tr -d '\r' | tail -n1)
  size=${size:-0}
  if [[ "$size" -eq 0 ]]; then
    echo "!! ZERO-BYTE upload for $f => $url  (retry or use uguu.se)" >&2
  fi
  printf "%s => %s  (%s bytes)\n" "$f" "$url" "$size"
done
