"""
API package for regulusbox.

Exception hierarchy:
    RegulusBoxApiClientError (base)
    ├── RegulusBoxApiClientCommunicationError (network/timeout)
    │   └── RegulusBoxApiClientRateLimitError (429, carries retry_after)
    └── RegulusBoxApiClientAuthenticationError (401/403)

The coordinator maps them onto ConfigEntryAuthFailed and UpdateFailed; nothing else
in the integration imports this package.
"""

from .client import (
    FAN_SPEEDS,
    RegulusBoxApiClient,
    RegulusBoxApiClientAuthenticationError,
    RegulusBoxApiClientCommunicationError,
    RegulusBoxApiClientError,
    RegulusBoxApiClientRateLimitError,
)

__all__ = [
    "FAN_SPEEDS",
    "RegulusBoxApiClient",
    "RegulusBoxApiClientAuthenticationError",
    "RegulusBoxApiClientCommunicationError",
    "RegulusBoxApiClientError",
    "RegulusBoxApiClientRateLimitError",
]
