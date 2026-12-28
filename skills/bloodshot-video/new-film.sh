#!/usr/bin/env bash
# Start a film from a template: new-film.sh <name> <calm|hype> [workspace]
set -euo pipefail
SKILL="$(cd "$(dirname "$0")" && pwd)"
# Bloodshot keeps no backward compatibility before 1.0, so the templates are pinned to this commit.
PIN=df9398c85d6d90ecf75a249499ed77f9ffb78cb0

name="${1:-}"
style="${2:-}"
ws="${3:-$HOME/bloodshot-films}"
if [[ ! $name =~ ^[a-z][a-z0-9_]*$ || ($style != calm && $style != hype) ]]; then
  echo "usage: new-film.sh <name: a-z 0-9 _> <calm|hype> [workspace]" >&2
  exit 2
fi

if [[ ! -e $ws ]]; then
  git init -q "$ws"
  git -C "$ws" fetch -q --depth 1 https://github.com/anomalyco/bloodshot "$PIN"
  git -C "$ws" checkout -q FETCH_HEAD
fi
[[ -x $ws/scripts/bloodshot ]] || { echo "$ws is not a Bloodshot checkout" >&2; exit 1; }

film="$ws/src/examples/studies/$name"
voice="$ws/voice/$name"
[[ ! -e $film && ! -e $voice ]] || { echo "film '$name' already exists in $ws" >&2; exit 1; }
[[ -d $ws/.toolchain ]] || (cd "$ws" && ./scripts/bloodshot setup --no-oidn)

mkdir -p "$film" "$voice"
for f in "$SKILL/templates/$style"/*.blood; do
  sed "s/__FILM__/$name/g" "$f" > "$film/$(basename "$f")"
done
cp "$SKILL/templates/$style/lines.json" "$voice/"
python3 -I "$SKILL/tts.py" "$voice" --silent > /dev/null

echo "film:  $film"
echo "voice: $voice (silent placeholders)"
echo "next:  cd $ws && ./scripts/bloodshot build $name"
