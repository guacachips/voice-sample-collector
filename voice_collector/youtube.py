"""YouTube audio extraction functionality."""

import subprocess
import sys
from pathlib import Path
from typing import Optional


def check_ytdlp_installed() -> bool:
    """Check if yt-dlp is installed."""
    try:
        subprocess.run(
            ["yt-dlp", "--version"],
            capture_output=True,
            check=True
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def extract_youtube(
    url: str,
    start: float = 0,
    duration: Optional[float] = None,
    output: str = "sample.mp3",
    audio_format: str = "mp3"
) -> Path:
    """
    Extract audio from YouTube video.

    Args:
        url: YouTube video URL
        start: Start time in seconds (default: 0)
        duration: Duration in seconds (default: None - entire video)
        output: Output filename (default: "sample.mp3")
        audio_format: Audio format (default: "mp3")

    Returns:
        Path to the extracted audio file

    Raises:
        RuntimeError: If yt-dlp is not installed or extraction fails
        ValueError: If parameters are invalid
    """
    if not check_ytdlp_installed():
        raise RuntimeError(
            "yt-dlp is not installed. Install it with: pip install yt-dlp"
        )

    if start < 0:
        raise ValueError("Start time must be >= 0")

    if duration is not None and duration <= 0:
        raise ValueError("Duration must be > 0")

    # Prepare output path
    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Build yt-dlp command
    cmd = [
        "yt-dlp",
        "-x",  # Extract audio
        "--audio-format", audio_format,
        "-o", str(output_path.with_suffix("")),  # Output without extension
    ]

    # Add time range if specified
    if duration is not None:
        end_time = start + duration
        cmd.extend(["--download-sections", f"*{start}-{end_time}"])
    elif start > 0:
        # Start time only, download to end
        cmd.extend(["--download-sections", f"*{start}-inf"])

    cmd.append(url)

    print(f"Extracting audio from YouTube...")
    print(f"URL: {url}")
    print(f"Time range: {start}s - {start + duration if duration else 'end'}s")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )

        # yt-dlp adds the extension automatically
        final_output = output_path.with_suffix(f".{audio_format}")

        if not final_output.exists():
            raise RuntimeError(f"Output file not created: {final_output}")

        print(f"✓ Audio extracted successfully: {final_output}")
        return final_output

    except subprocess.CalledProcessError as e:
        print(f"Error: {e.stderr}", file=sys.stderr)
        raise RuntimeError(f"Failed to extract audio: {e.stderr}")
