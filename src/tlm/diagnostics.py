"""Minimal local diagnostic report with no network or private file access."""
import platform


def report() -> dict:
    return {
        "python": platform.python_version(),
        "os": platform.system(),
        "planned_locales": ["pt-PT", "en"],
    }
