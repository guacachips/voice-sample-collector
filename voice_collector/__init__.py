"""Voice Sample Collector - Audio extraction tool for AI researchers."""

from .youtube import extract_youtube
from .trim import trim_audio

__version__ = "0.1.0"
__all__ = ["extract_youtube", "trim_audio"]
