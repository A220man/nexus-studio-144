"""FastAPI application entry point for nexus-studio-144 (AutoClip)."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import BASE_DIR, HOST, PORT, WORKERS, MCP_NAME, MCP_VERSION, ENABLE_AUTO_MOTION, ENABLE_CHINESE_LOCALIZATION

app = FastAPI(
    title=MCP_NAME,
    version=MCP_VERSION,
    description="AutoClip — local-first AI clipping & MCP server, zero subscriptions",
)

# CORS — allow localhost for development and MCP clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:8000", "http://localhost:3000", "null"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"], summary="Health check")
async def health() -> dict:
    """Return service health status."""
    return {
        "status": "ok",
        "service": MCP_NAME,
        "version": MCP_VERSION,
        "host": HOST,
        "port": PORT,
    }


@app.get("/status", tags=["mcp"], summary="MCP status")
async def mcp_status() -> dict:
    """MCP protocol status endpoint."""
    return {
        "name": MCP_NAME,
        "version": MCP_VERSION,
        "auto_motion": ENABLE_AUTO_MOTION,
        "chinese_localization": ENABLE_CHINESE_LOCALIZATION,
        "data_dir": str(BASE_DIR / "data"),
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=HOST, port=PORT, workers=WORKERS)
