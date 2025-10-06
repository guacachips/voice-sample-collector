# Voice Sample Collector

Extract audio clips from YouTube or trim local audio files.

## Prerequisites

```bash
pip install yt-dlp
brew install ffmpeg  # macOS
# apt-get install ffmpeg  # Linux
```

## Install

```bash
git clone https://github.com/yourusername/voice-sample-collector.git
cd voice-sample-collector
pip install -e .
```

## Usage

### CLI

```bash
# YouTube: extract 5 minutes starting at 0s
voice-collect youtube "URL" 0 300 output.mp3

# Local: trim 10 seconds starting at 90s
voice-collect trim input.mp3 90 10 output.mp3

# Optional: specify format
voice-collect youtube "URL" 0 60 output.wav --format wav
```

### Python API

```python
from voice_collector import extract_youtube, trim_audio

extract_youtube(url="URL", start=0, duration=300, output="sample.mp3")
trim_audio(input_file="audio.mp3", start=60, duration=10, output="clip.mp3")
```

## License

MIT
