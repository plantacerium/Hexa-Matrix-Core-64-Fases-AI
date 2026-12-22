#!/usr/bin/env python3
"""
Crea el acceso directo de escritorio de Windows para HEXA-MATRIX Core-64
con el emblema matemático oficial (assets/hexamatrix_logo.ico).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def _escape_ps(val: str) -> str:
    return val.replace("'", "''")


def create_shortcut() -> Path:
    repo_dir = Path(__file__).resolve().parent
    script_path = repo_dir / "hexa_matrix_core_64_fases_ai.py"
    ico_path = repo_dir / "assets" / "hexamatrix_logo.ico"

    if not script_path.exists():
        raise FileNotFoundError(f"No se encontró el script principal: {script_path}")
    if not ico_path.exists():
        raise FileNotFoundError(
            f"No se encontró el icono {ico_path}. Ejecuta primero: python generate_logo.py"
        )

    exe_dir = Path(sys.executable).resolve().parent
    pythonw = exe_dir / "pythonw.exe"
    target_exe = pythonw if pythonw.exists() else Path(sys.executable).resolve()

    ps_script = (
        "$ws = New-Object -ComObject WScript.Shell; "
        "$desktop = [Environment]::GetFolderPath('Desktop'); "
        "$lnkPath = Join-Path $desktop 'HEXA-MATRIX Core-64.lnk'; "
        "$s = $ws.CreateShortcut($lnkPath); "
        f"$s.TargetPath = '{_escape_ps(str(target_exe))}'; "
        f"$s.Arguments = '\"{_escape_ps(str(script_path))}\"'; "
        f"$s.WorkingDirectory = '{_escape_ps(str(repo_dir))}'; "
        f"$s.IconLocation = '{_escape_ps(str(ico_path))},0'; "
        "$s.Description = 'HEXA-MATRIX Core-64 — Plataforma Bio-Informacional Soberana v4.0'; "
        "$s.Save(); "
        "Write-Output $lnkPath"
    )

    result = subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps_script],
        capture_output=True,
        text=True,
        check=True,
    )
    shortcut_path = Path(result.stdout.strip())
    if not shortcut_path.exists():
        raise RuntimeError(f"El acceso directo no fue creado en: {shortcut_path}")
    return shortcut_path


def main() -> None:
    if sys.platform != "win32":
        print("Este script crea accesos directos .lnk en Windows.")
        sys.exit(0)
    lnk = create_shortcut()
    print(f"OK Acceso directo creado: {lnk}")


if __name__ == "__main__":
    main()
