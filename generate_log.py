"""Root-level entry point so `import generate_log` works from the repo root.

The implementation lives in lib/generate_log.py; this file re-exports it.
"""

from lib.generate_log import fetch_data, generate_log, main

__all__ = ["fetch_data", "generate_log", "main"]

if __name__ == "__main__":
    import sys

    sys.exit(main())