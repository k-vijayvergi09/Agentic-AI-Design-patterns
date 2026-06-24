import os
from pathlib import Path


def load_environment(env_file: str = ".env") -> None:
    """Load environment variables from a local .env file if present."""
    env_path = Path(__file__).resolve().parent / env_file
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'\"")
        os.environ.setdefault(key, value)


def get_env(name: str, default: str | None = None) -> str | None:
    """Return an environment variable after loading a local .env file."""
    load_environment()
    return os.getenv(name, default)
