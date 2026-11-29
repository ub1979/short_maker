"""Small JSON-file storage. Everything lives under ./data so the app is portable."""
from __future__ import annotations

import json
import re
import threading
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PROJECTS = DATA / "projects"
TEMPLATES = DATA / "templates"
ASSETS = DATA / "assets"
for d in (PROJECTS, TEMPLATES, ASSETS):
    d.mkdir(parents=True, exist_ok=True)

_lock = threading.RLock()
SAFE_ID = re.compile(r"^[a-z0-9-]{4,64}$")


def new_id() -> str:
    return uuid.uuid4().hex[:12]


def check_id(value: str) -> str:
    if not SAFE_ID.match(value or ""):
        raise ValueError("Invalid id")
    return value


def read_json(path: Path, default=None):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def write_json(path: Path, data) -> None:
    with _lock:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=1))
        tmp.replace(path)


# ---------- projects ----------

def project_dir(pid: str) -> Path:
    return PROJECTS / check_id(pid)


def load_project(pid: str) -> dict | None:
    return read_json(project_dir(pid) / "project.json")


def save_project(project: dict) -> None:
    project["updated"] = time.time()
    write_json(project_dir(project["id"]) / "project.json", project)


def update_project(pid: str, fn):
    """Read-modify-write under the global lock so worker threads don't clobber edits."""
    with _lock:
        project = load_project(pid)
        if project is None:
            raise KeyError(pid)
        result = fn(project)
        save_project(project)
        return result


def list_projects() -> list[dict]:
    out = []
    for p in PROJECTS.glob("*/project.json"):
        data = read_json(p)
        if data:
            out.append(data)
    out.sort(key=lambda p: p.get("created", 0), reverse=True)
    return out


def find_clip(project: dict, cid: str) -> dict:
    for clip in project.get("clips", []):
        if clip["id"] == cid:
            return clip
    raise KeyError(cid)


# ---------- settings / brand ----------

DEFAULT_SETTINGS = {
    "active_connection": "claude",
    # mlx-whisper model for Transcribe and lyrics auto-sync (Silero VAD guards it).
    "whisper_model": "mlx-community/whisper-small-mlx",
    "connections": [
        {"id": "claude", "name": "Claude (signed-in Claude Code)", "engine": "claude-cli", "model": "claude-sonnet-5-5"},
        {"id": "codex", "name": "Codex CLI", "engine": "codex", "model": ""},
        {"id": "ollama", "name": "Ollama (local)", "engine": "ollama", "base_url": "http://127.0.0.1:11434", "model": ""},
    ],
}

DEFAULT_BRAND = {"channel": "Your Channel", "handle": "@yourchannel", "logo": "", "links": ["youtube.com/@yourchannel"], "cta": "Full video on the channel"}


def load_settings() -> dict:
    data = read_json(DATA / "settings.json")
    if not data:
        data = json.loads(json.dumps(DEFAULT_SETTINGS))
        write_json(DATA / "settings.json", data)
    return data


def save_settings(data: dict) -> None:
    write_json(DATA / "settings.json", data)


# Several channels ("brands"): data/brands.json = {"brands": [...], "default": id}.
# "default" is the channel used last; a new video starts with it. The old single
# data/brand.json becomes the first channel.
def load_brands() -> dict:
    data = read_json(DATA / "brands.json")
    if not data or not data.get("brands"):
        first = {**DEFAULT_BRAND, **(read_json(DATA / "brand.json") or {}), "id": new_id()}
        data = {"brands": [first], "default": first["id"]}
        write_json(DATA / "brands.json", data)
    if not any(b["id"] == data.get("default") for b in data["brands"]):
        data["default"] = data["brands"][0]["id"]
    data["brands"] = [{**DEFAULT_BRAND, **b} for b in data["brands"]]
    return data


def save_brands(data: dict) -> None:
    write_json(DATA / "brands.json", data)


def get_brand(bid: str | None = None) -> dict:
    data = load_brands()
    for b in data["brands"]:
        if b["id"] == bid:
            return b
    return next(b for b in data["brands"] if b["id"] == data["default"])


def load_brand() -> dict:  # the default channel (kept for older callers)
    return get_brand()
