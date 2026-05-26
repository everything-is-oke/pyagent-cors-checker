"""CORS policy analyzer that detects misconfigured headers, wildcard origins, and potential cross-origin attack vectors"""

from .core import CorsChecker

__all__ = ["CorsChecker"]
__version__ = "1.0.0"
