import os


class Sandbox:
    """
    Gestisce un ambiente sicuro per le operazioni su file.
    Di default lavora dentro 'workspace'.
    In modalità unsafe permette percorsi assoluti.
    """

    def __init__(self, base_dir: str = "workspace", unsafe: bool = False):
        self.unsafe = unsafe
        self.base_dir = os.path.abspath(base_dir)
        os.makedirs(self.base_dir, exist_ok=True)

    def resolve_path(self, path: str) -> str:
        if self.unsafe:
            # modalità pericolosa: accetta percorsi assoluti
            return os.path.abspath(path)

        # modalità sicura: tutto dentro workspace
        full_path = os.path.abspath(os.path.join(self.base_dir, path))
        if not full_path.startswith(self.base_dir):
            raise PermissionError(f"Accesso negato fuori dalla sandbox: {path}")
        return full_path
