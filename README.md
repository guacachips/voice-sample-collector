# Voice Sample Collector

A simple, powerful audio extraction tool for AI researchers. Extract audio clips from YouTube videos or trim local audio files with a single command.

## Features

- **YouTube Extraction**: Download audio from YouTube with precise time ranges
- **Local Trimming**: Extract segments from local audio files
- **CLI & Library**: Use as a command-line tool or import into your Python code
- **Format Support**: MP3, WAV, FLAC, OGG, M4A
- **Zero Dependencies**: Uses system `yt-dlp` and `ffmpeg` (tools you likely already have)

## Prerequisites

Before installation, ensure you have:

```bash
# yt-dlp (for YouTube extraction)
pip install yt-dlp

# ffmpeg (for audio processing)
# macOS:
brew install ffmpeg

# Ubuntu/Debian:
sudo apt-get install ffmpeg

# Windows:
# Download from https://ffmpeg.org/download.html
```

## Installation

### For Development / From Source

```bash
# Clone the repository
git clone https://github.com/yourusername/voice-sample-collector.git
cd voice-sample-collector

# Install in editable mode
pip install -e .
```

### Future: Via pip (once published)

```bash
pip install voice-sample-collector
```

## Quick Start

### Command Line Usage

#### Extract from YouTube

```bash
# Extract first 5 minutes (300 seconds) from a video
voice-collect youtube "https://youtube.com/watch?v=VIDEO_ID" 0 300 output.mp3

# Extract 10 seconds starting at the 1-minute mark
voice-collect youtube "https://youtube.com/watch?v=VIDEO_ID" 60 10 sample.mp3

# Extract from 2:30 to end of video
voice-collect youtube "https://youtube.com/watch?v=VIDEO_ID" 150 output.mp3

# Specify audio format
voice-collect youtube "https://youtube.com/watch?v=VIDEO_ID" 0 60 --format wav
```

#### Trim Local Audio Files

```bash
# Extract 10 seconds starting at 1:30 (90 seconds)
voice-collect trim input.mp3 90 10 output.mp3

# Auto-generate output filename (creates input_trimmed.mp3)
voice-collect trim voice.mp3 60 5

# Convert format while trimming
voice-collect trim audio.wav 30 15 output.mp3 --format mp3
```

### Python Library Usage

```python
from voice_collector import extract_youtube, trim_audio

# Extract from YouTube
extract_youtube(
    url="https://youtube.com/watch?v=VIDEO_ID",
    start=0,
    duration=300,
    output="sample.mp3"
)

# Trim local file
trim_audio(
    input_file="recording.mp3",
    start=60,
    duration=10,
    output="clip.mp3"
)
```

## Use Cases

### For AI/ML Researchers

```python
# Collect voice samples for TTS training
from voice_collector import extract_youtube

speakers = [
    ("https://youtube.com/watch?v=speaker1", "speaker1.mp3"),
    ("https://youtube.com/watch?v=speaker2", "speaker2.mp3"),
]

for url, output in speakers:
    extract_youtube(url, start=0, duration=300, output=f"data/{output}")
```

### Creating Test Datasets

```python
# Extract multiple segments from a long recording
from voice_collector import trim_audio

segments = [
    (0, 10),    # First 10 seconds
    (60, 10),   # 10 seconds at 1 minute
    (120, 10),  # 10 seconds at 2 minutes
]

for i, (start, duration) in enumerate(segments):
    trim_audio(
        input_file="long_recording.mp3",
        start=start,
        duration=duration,
        output=f"samples/segment_{i:03d}.mp3"
    )
```

### Batch Processing

```python
import json
from pathlib import Path
from voice_collector import extract_youtube

# Load dataset config
with open("dataset.json") as f:
    dataset = json.load(f)

# Process each entry
for item in dataset:
    output_path = Path("samples") / item["output"]
    extract_youtube(
        url=item["url"],
        start=item["start"],
        duration=item["duration"],
        output=str(output_path)
    )
```

## Command Reference

### `youtube` command

```
voice-collect youtube URL START [DURATION] [OUTPUT] [--format FORMAT]

Arguments:
  URL           YouTube video URL
  START         Start time in seconds
  DURATION      Duration in seconds (optional, default: until end)
  OUTPUT        Output filename (default: sample.mp3)

Options:
  --format      Audio format: mp3, wav, flac, ogg, m4a (default: mp3)
```

### `trim` command

```
voice-collect trim INPUT START DURATION [OUTPUT] [--format FORMAT]

Arguments:
  INPUT         Input audio file path
  START         Start time in seconds
  DURATION      Duration in seconds
  OUTPUT        Output filename (optional, auto-generated if omitted)

Options:
  --format      Output format (default: same as input)
```

## Time Format Tips

All times are in **seconds**:

- `0` = Start of file
- `60` = 1 minute
- `90` = 1 minute 30 seconds
- `300` = 5 minutes
- `3600` = 1 hour

## Project Structure

```
voice-sample-collector/
├── voice_collector/        # Main package
│   ├── __init__.py        # Package exports
│   ├── cli.py             # Command-line interface
│   ├── youtube.py         # YouTube extraction
│   └── trim.py            # Local audio trimming
├── samples/               # Output directory (gitignored)
├── tests/                 # Unit tests
├── pyproject.toml         # Package configuration
├── README.md
└── LICENSE
```

## Error Handling

The tool provides clear error messages:

```bash
# Missing yt-dlp
Error: yt-dlp is not installed. Install it with: pip install yt-dlp

# Missing ffmpeg
Error: ffmpeg is not installed. Install it with: brew install ffmpeg (macOS)

# Invalid time range
Error: Start time must be >= 0

# File not found
Error: Input file not found: audio.mp3
```

## Contributing

Contributions welcome! This tool is designed to stay simple and focused.

**Guidelines:**
- Keep it simple - avoid adding heavy dependencies
- Write clear error messages
- Add tests for new features
- Update documentation

## License

MIT License - See LICENSE file for details

## Acknowledgments

Built with:
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - YouTube download tool
- [ffmpeg](https://ffmpeg.org/) - Audio/video processing

## FAQ

**Q: Why not use library X for YouTube downloads?**
A: We use system `yt-dlp` because AI researchers often already have it installed, and it's regularly updated to handle YouTube changes.

**Q: Can I use this for commercial projects?**
A: Yes (MIT license), but ensure you have rights to the audio content you're extracting.

**Q: What about copyright?**
A: This tool is for research and personal use. Always respect copyright laws and content creator rights.

**Q: Can I extract audio from other platforms besides YouTube?**
A: Currently only YouTube is supported, but `yt-dlp` supports many platforms. PRs welcome!

**Q: Why does trimming sometimes re-encode the audio?**
A: If codec copy fails (incompatible formats), the tool automatically re-encodes. This is slower but ensures compatibility.

## Roadmap

- [ ] Batch processing from CSV/JSON
- [ ] Progress bars for long downloads
- [ ] Audio quality presets
- [ ] Automatic silence trimming
- [ ] Support for more video platforms

---

**Made for AI researchers, by AI researchers.**
