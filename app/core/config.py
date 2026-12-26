"""Configuration and settings for nexus-studio-144 (AutoClip)."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

# Ensure directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# Server settings
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8000"))
WORKERS = int(os.getenv("WORKERS", "1"))

# MCP settings
MCP_NAME = os.getenv("MCP_NAME", "nexus-studio-mcp")
MCP_VERSION = os.getenv("MCP_VERSION", "0.1.0")

# Feature flags
ENABLE_AUTO_MOTION = os.getenv("ENABLE_AUTO_MOTION", "0") == "1"
ENABLE_CHINESE_LOCALIZATION = os.getenv("ENABLE_CHINESE_LOCALIZATION", "1") == "1"
