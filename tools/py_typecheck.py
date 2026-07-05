"""Tool: Run mypy type checking on a Python file."""

import subprocess
import sys


def py_typecheck(filepath: str) -> dict:
    """Run mypy type checking on a Python file."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "mypy", filepath],
            capture_output=True,
            text=True,
            timeout=60,
        )
        return {
            "ok": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode,
        }
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "mypy timed out (60s)"}
    except FileNotFoundError:
        return {"ok": False, "error": "mypy not installed. Run: pip install mypy"}
    except Exception as e:
        return {"ok": False, "error": str(e)}
