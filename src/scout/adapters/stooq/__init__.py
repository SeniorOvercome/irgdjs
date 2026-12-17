# free signals: https://194-242-56-10.sslip.io/m/gh
"""stooq adapter — keyless CSV price history, used as a fallback when yfinance is unavailable."""

from .prices import StooqPrices

__all__ = ["StooqPrices"]
