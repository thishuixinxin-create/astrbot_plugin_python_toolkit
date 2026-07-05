"""_registry.py - Register all Python dev tools as AstrBot FunctionTools."""

from ._helpers import make_tool

# Import tool functions
from .py_typecheck import py_typecheck
from .py_format import py_format
from .py_sort_imports import py_sort_imports
from .ruff_format import ruff_format
from .test_with_coverage import test_with_coverage
from .run_precommit import run_precommit


# === Tool definitions ===

PyTypecheckTool = make_tool(
    "py_typecheck",
    "Run mypy type checking on a Python file. Returns type errors and warnings.",
    {
        "type": "object",
        "properties": {
            "filepath": {
                "type": "string",
                "description": "Path to the Python file to type-check",
            }
        },
        "required": ["filepath"],
    },
    py_typecheck,
)

PyFormatTool = make_tool(
    "py_format",
    "Format a Python file using black auto-formatter.",
    {
        "type": "object",
        "properties": {
            "filepath": {
                "type": "string",
                "description": "Path to the Python file to format",
            }
        },
        "required": ["filepath"],
    },
    py_format,
)

PySortImportsTool = make_tool(
    "py_sort_imports",
    "Sort and organize Python import statements using isort.",
    {
        "type": "object",
        "properties": {
            "filepath": {
                "type": "string",
                "description": "Path to the Python file whose imports to sort",
            }
        },
        "required": ["filepath"],
    },
    py_sort_imports,
)

RuffFormatTool = make_tool(
    "ruff_format",
    "Format a Python file using ruff (fast Rust-based formatter).",
    {
        "type": "object",
        "properties": {
            "filepath": {
                "type": "string",
                "description": "Path to the Python file to format with ruff",
            }
        },
        "required": ["filepath"],
    },
    ruff_format,
)

TestWithCoverageTool = make_tool(
    "test_with_coverage",
    "Run pytest with coverage reporting. Returns test results and coverage report.",
    {
        "type": "object",
        "properties": {
            "project_dir": {
                "type": "string",
                "description": "Root directory of the project to test",
            },
            "test_path": {
                "type": "string",
                "description": "Optional specific test file or directory to run",
            },
        },
        "required": ["project_dir"],
    },
    test_with_coverage,
)

RunPrecommitTool = make_tool(
    "run_precommit",
    "Run pre-commit hooks on all files in a project directory.",
    {
        "type": "object",
        "properties": {
            "project_dir": {
                "type": "string",
                "description": "Root directory of the project with .pre-commit-config.yaml",
            }
        },
        "required": ["project_dir"],
    },
    run_precommit,
)


# Registry exports
ALL_TOOLS = {
    "py_typecheck": PyTypecheckTool,
    "py_format": PyFormatTool,
    "py_sort_imports": PySortImportsTool,
    "ruff_format": RuffFormatTool,
    "test_with_coverage": TestWithCoverageTool,
    "run_precommit": RunPrecommitTool,
}

TOOL_GROUPS = {
    "python_dev": list(ALL_TOOLS.keys()),
}
