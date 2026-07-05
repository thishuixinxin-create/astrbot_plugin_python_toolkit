"""Helper: make_tool function for AstrBot FunctionTool registration."""

from dataclasses import dataclass, field

from astrbot.api import FunctionTool as _AstrBotFunctionTool


@dataclass
class FunctionTool(_AstrBotFunctionTool):
    """AstrBot v4.16+ compatible base class."""
    pass


def make_tool(name: str, description: str, parameters: dict, fn):
    """Create a FunctionTool class from a function (irmia_devkit compatible)."""
    _T_dict = {
        '__annotations__': {'name': str, 'description': str, 'parameters': dict},
        'name': name,
        'description': description,
        'parameters': field(default_factory=lambda: parameters),
    }
    _T = type(name.title().replace('_', '') + 'Tool', (FunctionTool,), _T_dict)
    _T = dataclass(_T)

    async def call(self, context, **kwargs):
        try:
            clean = {k: v for k, v in kwargs.items() if v is not None}
            result = fn(**clean)
            if isinstance(result, dict):
                return {"ok": result.get("ok", True), "result": result}
            return {"ok": True, "result": str(result)}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    _T.call = call
    return _T
