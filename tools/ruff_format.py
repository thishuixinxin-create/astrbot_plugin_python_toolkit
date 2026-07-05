"""Tool: Format Python code with ruff."""

import subprocess
import sys


def ruff_format(filepath: str) -> dict:
    """Format a Python file with ruff."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "ruff", "format", filepath],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return {
            "ok": True,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode,
        }
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "ruff timed out (30s)"}
    except FileNotFoundError:
        return {"ok": False, "error": "ruff not installed. Run: pip install ruff"}
    except Exception as e:
        return {"ok": False, "error": str(e)}
