"""Run this script to apply Django migrations to the Render PostgreSQL database.

Run from any directory with the project virtual environment's Python:
    python render.py

Use the database's external hostname when running this script locally. The
internal Render hostname is only reachable from services inside Render.
"""

import getpass
import os
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROJECT_DIR = ROOT / "student_information_system"
sys.path.insert(0, str(PROJECT_DIR))
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE", "student_information_system.settings"
)
os.environ["DB_ENGINE"] = "django.db.backends.postgresql"
os.environ.setdefault("DB_PORT", "5432")


def ask(name, prompt, default=None):
    """Use an existing environment value or ask for one without echoing secrets."""
    value = os.environ.get(name)
    if value:
        return value
    suffix = f" [{default}]" if default else ""
    entered = input(f"{prompt}{suffix}: ").strip()
    return entered or default or ""


def main():
    os.environ["DB_HOST"] = ask("DB_HOST", "Render external database host")
    os.environ["DB_PORT"] = ask("DB_PORT", "Database port", "5432")
    os.environ["DB_NAME"] = ask("DB_NAME", "Database name")
    os.environ["DB_USER"] = ask("DB_USER", "Database user")

    password = os.environ.get("DB_PASSWORD")
    if not password:
        password = getpass.getpass("Database password (input hidden): ")
    os.environ["DB_PASSWORD"] = password
    # Render external PostgreSQL connections require TLS; libpq reads this.
    os.environ["PGSSLMODE"] = "require"

    required = ("DB_HOST", "DB_NAME", "DB_USER", "DB_PASSWORD")
    if any(not os.environ.get(key) for key in required):
        raise SystemExit("Database settings are incomplete; no migration was run.")

    os.chdir(PROJECT_DIR)
    from django.core.management import execute_from_command_line

    for database in ("default", "teachers"):
        print(f"Applying migrations to the Render {database} database alias...")
        execute_from_command_line(
            [str(ROOT / "render.py"), "migrate", f"--database={database}"]
        )


if __name__ == "__main__":
    main()
