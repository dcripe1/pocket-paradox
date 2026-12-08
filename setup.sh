#!/usr/bin/env bash
# Installs everything the pipeline needs. Safe to run repeatedly.
set -euo pipefail
cd "$(dirname "$0")"
python3 -c "import piper_tts, kokoro_onnx, soundfile" 2>/dev/null || pip install -q piper-tts kokoro-onnx soundfile numpy pillow
if [ ! -f voices/en-us-libritts-high/en-us-libritts-high.onnx ]; then
  mkdir -p voices/en-us-libritts-high
  curl -sSL https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-libritts-high.tar.gz \
    | tar xz -C voices/en-us-libritts-high
fi
# Kokoro narrator (Apache-2.0), served from GitHub releases
if [ ! -f voices/kokoro/kokoro-v1.0.onnx ]; then
  mkdir -p voices/kokoro
  for f in kokoro-v1.0.onnx voices-v1.0.bin; do
    curl -sSL -o voices/kokoro/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f
  done
fi
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
echo "setup ok"
