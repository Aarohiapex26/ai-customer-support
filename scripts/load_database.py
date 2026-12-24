import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    subprocess.run(["supabase", "db", "push"], cwd=PROJECT_ROOT, check=True)


if __name__ == "__main__":
    main()
