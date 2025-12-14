
import ast
from typing import Any, Dict, List
from datetime import datetime

ALLOWED_BUILTINS = {
    "len": len,
    "sum": sum,
    "min": min,
    "max": max,
    "sorted": sorted,
    "range": range,
    "enumerate": enumerate,
    "any": any,
    "all": all,
    "list": list,
    "dict": dict,
    "set": set,
    "tuple": tuple,
    "str": str,
    "int": int,
    "float": float,
    "bool": bool,
    "abs": abs,
    "isinstance": isinstance
}

BANNED_CALL_NAMES = {
    "open", "exec", "eval", "compile", "__import__", "input",
    "globals", "locals", "vars", "dir",
}

BANNED_NODES = (
    ast.Import, ast.ImportFrom, ast.With, ast.AsyncWith,
    ast.ClassDef, ast.Try, ast.Raise,
    ast.Global, ast.Nonlocal,
)

class CodeRunner:

    def validate_code(self, code: str) -> dict:
        tree = ast.parse(code)

        for node in ast.walk(tree):
            if isinstance(node, BANNED_NODES):
                error = f"Disallowed syntax: {type(node).__name__}"
                print(error)
                return {"success": False, "error": error}

            if isinstance(node, ast.Name) and node.id.startswith("__"):
                error = "Disallowed identifier"
                print(error)
                return {"success": False, "error": error}
            
            if isinstance(node, ast.Attribute) and node.attr.startswith("__"):
                error = "Disallowed attribute access"
                print(error)
                return {"success": False, "error": error}

            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in BANNED_CALL_NAMES:
                    error = f"Disallowed call: {node.func.id}"
                    print(error)
                    return {"success": False, "error": error}
        
        return {"success": True}


    def run_code(self, code: str, data: Dict[str, List[str]]) -> Any:
        validated = self.validate_code(code)
        
        if validated['success']:
            env: Dict[str, Any] = {
                "__builtins__": ALLOWED_BUILTINS,
                "DATA": data,
                "datetime": datetime,
                "parse_ts": lambda s: datetime.strptime(s, "%Y-%m-%d %H:%M:%S.%f"),
            }
            local_vars: Dict[str, Any] = {}
            
            try:
                exec(compile(code, "<agent_code>", "exec"), env, local_vars)
            except Exception as e:
                return {"error": f"Runtime error: {e}"}

            if "result" not in local_vars:
                return {"error": "Your code must set a variable named `result` (JSON-serializable)."}

            return local_vars["result"]
        else:
            return {
                "error": f"Code failed to be validated: {validated['error']}"
            }