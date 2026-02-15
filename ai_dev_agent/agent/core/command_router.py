import subprocess
from ai_dev_agent.agent.filesystem.file_manager import FileManager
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


class CommandRouter:
    def __init__(self, unsafe: bool = False):
        self.fs = FileManager(unsafe=unsafe)
        self.unsafe = unsafe

    def route(self, action):
        if isinstance(action, MessageAction):
            return action.content

        if isinstance(action, CreateFileAction):
            return self.fs.create_file(action.path, action.content)

        if isinstance(action, UpdateFileAction):
            return self.fs.update_file(action.path, action.content)

        if isinstance(action, CreateFolderAction):
            return self.fs.create_folder(action.path)

        if isinstance(action, CopyFileAction):
            return self.fs.copy_file(action.src, action.dst)

        if isinstance(action, MoveFileAction):
            return self.fs.move_file(action.src, action.dst)

        if isinstance(action, DeleteFileAction):
            return self.fs.delete_file(action.path)

        if isinstance(action, RunShellAction):
            if not self.unsafe:
                return "Esecuzione comandi shell non permessa in modalità sicura."
            return self._run_shell(action.command, action.cwd)

        return "Azione non gestita."

    def _run_shell(self, command: str, cwd: str | None = None) -> str:
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=cwd,
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                return f"Errore comando:\n{result.stderr}"
            return result.stdout or "Comando eseguito."
        except Exception as e:
            return f"Errore esecuzione comando: {e}"
