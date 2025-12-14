
from typing import Literal, Any
import json

Speaker = Literal['USER', 'AGENT']
Action = Literal['run_python', "final_answer", "reason_step", "user_input", "ask_user", "resolve_objects"]
class Event:
    def __init__(self, speaker: Speaker, action: Action, content: str, result: Any = None):
        self.speaker = speaker
        self.action = action
        self.content = content
        self.result = result

    def gen_map(self) -> dict:
        return {
            "speaker": self.speaker,
            "action": self.action,
            "content": self.content,
            "result": self.result,
        }

class EventState:
    def __init__(self):
        self.memState: list[dict] = []
    
    def update_state(self, item: Event):
        self.memState.append(item.gen_map())
    
    def render(self) -> str:
        lines = []
        for e in self.memState:
            speaker = e["speaker"]
            action = e["action"]
            content = e.get("content", "")
            result = e.get("result", None)

            if action == "user_input":
                lines.append(f"[{speaker}] {content}")

            elif action == "reason_step":
                lines.append(f"[{speaker} reason_step] {content}")

            elif action == "run_python":
                lines.append(f"[{speaker} run_python CODE]\n{content}")
                if result is not None:
                    lines.append(f"[TOOL run_python RESULT]\n{json.dumps(result)}")
            
            elif action == "ask_user":
                lines.append(f"[{speaker} ask_user QUESTION]\n{content}")
                if result is not None:
                    lines.append(f"[TOOL ask_user RESULT]\n{json.dumps(result)}")
            
            elif action == "resolve_objects":
                lines.append(f"[{speaker} resolve_objects REQUEST]\n{content}")
                if result is not None:
                    lines.append(f"[TOOL resolve_objects RESULT]\n{json.dumps(result)}")

            elif action == "final_answer":
                lines.append(f"[{speaker} final_answer] {content}")

        return "\n\n".join(lines)