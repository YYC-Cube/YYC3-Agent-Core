"""Package version — single source of truth is ``pyproject.toml`` ``[project].version``.

Resolved at runtime from the installed distribution metadata so callers never
need to keep a second hardcoded copy in sync.
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

_DISTRIBUTION_NAMES = ("yyc3-harness", "octop-harness")

__version__ = "0.0.0+unknown"
for _name in _DISTRIBUTION_NAMES:
    try:
        __version__ = version(_name)
        break
    except PackageNotFoundError:  # pragma: no cover - bare source tree without install
        continue
