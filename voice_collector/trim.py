"""Local audio file trimming functionality."""

import subprocess
import sys
from pathlib import Path
from typing import Optional


def check_ffmpeg_installed() -> bool:
    """Check if ffmpeg is installed."""
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            check=True
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def trim_audio(
    input_file: str,
    start: float,
    duration: float,
    output: Optional[str] = None,
    audio_format: Optional[str] = None
) -> Path:
    """
    Trim a local audio file.

    Args:
        input_file: Path to input audio file
        start: Start time in seconds
        duration: Duration in seconds
        output: Output filename (default: auto-generated from input)
        audio_format: Output format (default: same as input)

    Returns:
        Path to the trimmed audio file

    Raises:
        RuntimeError: If ffmpeg is not installed or trimming fails
        ValueError: If parameters are invalid
        FileNotFoundError: If input file doesn't exist
    """
    if not check_ffmpeg_installed():
        raise RuntimeError(
            "ffmpeg is not installed. Install it with: brew install ffmpeg (macOS) "
            "or apt-get install ffmpeg (Linux)"
        )

    input_path = Path(input_file)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    if start < 0:
        raise ValueError("Start time must be >= 0")

    if duration <= 0:
        raise ValueError("Duration must be > 0")

    # Determine output path
    if output is None:
        # Auto-generate: input_trimmed.ext
        output_path = input_path.with_stem(f"{input_path.stem}_trimmed")
    else:
        output_path = Path(output)

    # Determine format
    if audio_format:
        output_path = output_path.with_suffix(f".{audio_format}")
    elif not output_path.suffix:
        # Use input format if no extension provided
        output_path = output_path.with_suffix(input_path.suffix)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Build ffmpeg command
    cmd = [
        "ffmpeg",
        "-i", str(input_path),
        "-ss", str(start),
        "-t", str(duration),
        "-c", "copy",  # Copy codec (fast, no re-encoding)
        "-y",  # Overwrite output file
        str(output_path)
    ]

    print(f"Trimming audio file...")
    print(f"Input: {input_path}")
    print(f"Time range: {start}s - {start + duration}s ({duration}s duration)")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )

        if not output_path.exists():
            raise RuntimeError(f"Output file not created: {output_path}")

        print(f"✓ Audio trimmed successfully: {output_path}")
        return output_path

    except subprocess.CalledProcessError as e:
        # If codec copy fails, try re-encoding
        if "-c copy" in cmd:
            print("Codec copy failed, trying with re-encoding...")
            cmd[cmd.index("-c") + 1] = "aac"  # Use AAC codec
            try:
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    check=True
                )
                print(f"✓ Audio trimmed successfully (re-encoded): {output_path}")
                return output_path
            except subprocess.CalledProcessError as e2:
                print(f"Error: {e2.stderr}", file=sys.stderr)
                raise RuntimeError(f"Failed to trim audio: {e2.stderr}")

        print(f"Error: {e.stderr}", file=sys.stderr)
        raise RuntimeError(f"Failed to trim audio: {e.stderr}")
