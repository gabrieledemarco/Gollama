import json
from ai_dev_agent.agent.models.actions import (
    MessageAction,
    CreateFileAction,
    UpdateFileAction,
    CreateFolderAction,
    CopyFileAction,
    MoveFileAction,
    DeleteFileAction,
    RunShellAction,
)


class ActionParser:
    def parse(self, llm_response: str):
        try:
            data = json.loads(llm_response)
        except json.JSONDecodeError:
            return MessageAction(content=llm_response)

        action = data.get("action")

        match action:
            case "message":
                return MessageAction(content=data.get("content", ""))

            case "create_file":
                return CreateFileAction(
                    path=data.get("path"),
                    content=data.get("content", "")
                )

            case "update_file":
                return UpdateFileAction(
                    path=data.get("path"),
                    content=data.get("content", "")
                )

            case "create_folder":
                return CreateFolderAction(path=data.get("path"))

            case "copy_file":
                return CopyFileAction(
                    src=data.get("src"),
                    dst=data.get("dst")
                )

            case "move_file":
                return MoveFileAction(
                    src=data.get("src"),
                    dst=data.get("dst")
                )

            case "delete_file":
                return DeleteFileAction(
                    path=data.get("path")
                )

            case "run_shell":
                return RunShellAction(
                    command=data.get("command", ""),
                    cwd=data.get("cwd")
                )

            case _:
                return MessageAction(content=f"Azione sconosciuta: {action}")
