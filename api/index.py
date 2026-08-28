"""Vercel entrypoint for the Dash application."""

import importlib.util
from importlib.machinery import SourceFileLoader
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP_PATH = PROJECT_ROOT / "task5"

loader = SourceFileLoader("dashboard_app", str(APP_PATH))
spec = importlib.util.spec_from_loader("dashboard_app", loader)
if spec is None or spec.loader is None:
    raise ImportError(f"Unable to load Dash application from {APP_PATH}")

dashboard_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dashboard_module)

# Vercel's Python runtime accepts the underlying WSGI server exposed by Dash.
app = dashboard_module.app.server