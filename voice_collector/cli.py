"""Command-line interface for voice-sample-collector."""

import argparse
import sys
from pathlib import Path

from . import __version__
from .youtube import extract_youtube
from .trim import trim_audio


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Voice Sample Collector - Audio extraction tool for AI researchers",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Extract first 5 minutes from YouTube video
  %(prog)s youtube https://youtube.com/watch?v=VIDEO_ID 0 300 output.mp3

  # Extract 10 seconds starting at 1 minute mark
  %(prog)s youtube https://youtube.com/watch?v=VIDEO_ID 60 10 sample.mp3

  # Trim local audio file (10 seconds starting at 1:30)
  %(prog)s trim input.mp3 90 10 output.mp3

  # Trim and auto-generate output filename
  %(prog)s trim voice.mp3 60 5
        """
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}"
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # YouTube command
    youtube_parser = subparsers.add_parser(
        "youtube",
        help="Extract audio from YouTube video",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Extract audio from YouTube video with optional time range"
    )
    youtube_parser.add_argument(
        "url",
        help="YouTube video URL"
    )
    youtube_parser.add_argument(
        "start",
        type=float,
        help="Start time in seconds"
    )
    youtube_parser.add_argument(
        "duration",
        type=float,
        nargs="?",
        help="Duration in seconds (optional, default: until end)"
    )
    youtube_parser.add_argument(
        "output",
        nargs="?",
        default="sample.mp3",
        help="Output filename (default: sample.mp3)"
    )
    youtube_parser.add_argument(
        "--format",
        default="mp3",
        choices=["mp3", "wav", "flac", "ogg", "m4a"],
        help="Audio format (default: mp3)"
    )

    # Trim command
    trim_parser = subparsers.add_parser(
        "trim",
        help="Trim local audio file",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Extract a segment from a local audio file"
    )
    trim_parser.add_argument(
        "input",
        help="Input audio file path"
    )
    trim_parser.add_argument(
        "start",
        type=float,
        help="Start time in seconds"
    )
    trim_parser.add_argument(
        "duration",
        type=float,
        help="Duration in seconds"
    )
    trim_parser.add_argument(
        "output",
        nargs="?",
        help="Output filename (optional, auto-generated if not provided)"
    )
    trim_parser.add_argument(
        "--format",
        help="Output audio format (default: same as input)"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    try:
        if args.command == "youtube":
            output_path = extract_youtube(
                url=args.url,
                start=args.start,
                duration=args.duration,
                output=args.output,
                audio_format=args.format
            )
            print(f"\n✓ Success! Output: {output_path}")

        elif args.command == "trim":
            output_path = trim_audio(
                input_file=args.input,
                start=args.start,
                duration=args.duration,
                output=args.output,
                audio_format=args.format
            )
            print(f"\n✓ Success! Output: {output_path}")

    except Exception as e:
        print(f"\n✗ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
