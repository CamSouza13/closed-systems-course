import sys, nbformat
from nbclient import NotebookClient
from pathlib import Path
ok = True
for p in sorted(Path("notebooks").glob("*.ipynb")) + sorted(Path("solutions").glob("*.ipynb")):
    nb = nbformat.read(p, as_version=4)
    try:
        NotebookClient(nb, timeout=120, kernel_name="python3", resources={"metadata": {"path": str(p.parent)}}).execute()
        nbformat.write(nb, p); print("executed", p.name, "cells:", len(nb.cells))
    except Exception as e:
        ok = False; print("FAILED", p.name, str(e)[-600:])
sys.exit(0 if ok else 1)
