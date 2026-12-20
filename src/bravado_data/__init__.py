# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Official CLI and Python client for Bravado market data."""

__version__ = "0.1.0"

from .auth import Credentials, load_credentials  # noqa: E402  (after __version__, which client.py reads)
from .client import ApiError, Client, UnknownOutcome  # noqa: E402

__all__ = ["ApiError", "Client", "Credentials", "UnknownOutcome", "__version__", "load_credentials"]
