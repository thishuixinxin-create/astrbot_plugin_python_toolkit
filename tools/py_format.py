"""Tool: Format Python code with black."""

import subprocess
import sys


def py_format(filepath: str) -> dict:
    """Format a Python file with black."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "black", filepath],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return {
            "ok": True,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode,
            "formatted": "reformatted" in result.stdout or "unchanged" not in result.stdout,
        }
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "black timed out (30s)"}
    except FileNotFoundError:
        return {"ok": False, "error": "black not installed. Run: pip install black"}
    except Exception as e:
        return {"ok": False, "error": str(e)}
