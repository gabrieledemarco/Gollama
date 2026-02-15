from dataclasses import dataclass


@dataclass
class BaseAction:
    pass


@dataclass
class MessageAction(BaseAction):
    content: str


@dataclass
class CreateFileAction(BaseAction):
    path: str
    content: str


@dataclass
class UpdateFileAction(BaseAction):
    path: str
    content: str


@dataclass
class CreateFolderAction(BaseAction):
    path: str


@dataclass
class CopyFileAction(BaseAction):
    src: str
    dst: str


@dataclass
class MoveFileAction(BaseAction):
    src: str
    dst: str


@dataclass
class DeleteFileAction(BaseAction):
    path: str


@dataclass
class RunShellAction(BaseAction):
    command: str
    cwd: str | None = None
