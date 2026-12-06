#!/usr/bin/env bash
# Installs everything the pipeline needs. Safe to run repeatedly.
set -euo pipefail
cd "$(dirname "$0")"
python3 -c "import piper_tts" 2>/dev/null || pip install -q piper-tts numpy pillow
if [ ! -f voices/en-us-libritts-high/en-us-libritts-high.onnx ]; then
  mkdir -p voices/en-us-libritts-high
  curl -sSL https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-libritts-high.tar.gz \
    | tar xz -C voices/en-us-libritts-high
fi
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
echo "setup ok"
