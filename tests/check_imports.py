"""Import each package the lectures build with, and print its version.

Run inside the quantecon environment: python tests/check_imports.py
Exits non-zero, after trying every package, if any fails to import.
"""
import importlib
import sys

# Installed with pip, from environment.yml.
BUILD = [
    "jupyter_book",
    "quantecon_book_theme",
    "sphinx_tojupyter",
    "sphinxext.rediraffe",
    "sphinx_reredirects",
    "sphinx_exercise",
    "sphinx_proof",
    "sphinxcontrib.youtube",
    "sphinx_togglebutton",
    "jupyterlab_myst",
    "jupytext",
]

# From the anaconda metapackage, and used across the lectures.
SCIENTIFIC = [
    "numpy",
    "scipy",
    "pandas",
    "matplotlib",
    "numba",
    "sympy",
    "statsmodels",
    "networkx",
]

failed = []
for name in BUILD + SCIENTIFIC:
    try:
        module = importlib.import_module(name)
    except Exception as exc:  # report every failure, not just the first
        failed.append(name)
        print(f"FAIL  {name}: {exc!r}")
    else:
        print(f"ok    {name} {getattr(module, '__version__', '')}")

if failed:
    sys.exit(f"{len(failed)} package(s) failed to import: {', '.join(failed)}")
