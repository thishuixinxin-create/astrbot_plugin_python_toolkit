"""
astrbot_plugin_python_toolkit - Python dev toolkit plugin
Provides: mypy type check, black format, isort, ruff format, pytest-cov, pre-commit
"""

import os
import json
import subprocess
from pathlib import Path

from astrbot.api import logger
from astrbot.api.star import Context, Star

from .tools._registry import ALL_TOOLS


class Main(Star):
    def __init__(self, context: Context, config: dict = None):
        super().__init__(context)
        self.context = context

        tools = []
        for tool_cls in ALL_TOOLS.values():
            tools.append(tool_cls())

        context.add_llm_tools(*tools)
        logger.info(f"Python Toolkit: registered {len(tools)} tools")
