import os
import shutil
from ai_dev_agent.agent.filesystem.sandbox import Sandbox


class FileManager:
    def __init__(self, unsafe: bool = False):
        self.sandbox = Sandbox(unsafe=unsafe)

    def create_file(self, path: str, content: str) -> str:
        full_path = self.sandbox.resolve_path(path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Creato file: {full_path}"

    def update_file(self, path: str, content: str) -> str:
        full_path = self.sandbox.resolve_path(path)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Aggiornato file: {full_path}"

    def create_folder(self, path: str) -> str:
        full_path = self.sandbox.resolve_path(path)
        os.makedirs(full_path, exist_ok=True)
        return f"Creata cartella: {full_path}"

    def copy_file(self, src: str, dst: str) -> str:
        src_path = self.sandbox.resolve_path(src)
        dst_path = self.sandbox.resolve_path(dst)
        os.makedirs(os.path.dirname(dst_path), exist_ok=True)
        shutil.copy2(src_path, dst_path)
        return f"Copiato file da {src_path} a {dst_path}"

    def move_file(self, src: str, dst: str) -> str:
        src_path = self.sandbox.resolve_path(src)
        dst_path = self.sandbox.resolve_path(dst)
        os.makedirs(os.path.dirname(dst_path), exist_ok=True)
        shutil.move(src_path, dst_path)
        return f"Spostato file da {src_path} a {dst_path}"

    def delete_file(self, path: str) -> str:
        full_path = self.sandbox.resolve_path(path)
        if os.path.exists(full_path):
            os.remove(full_path)
            return f"Eliminato file: {full_path}"
        return f"File non trovato: {full_path}"
