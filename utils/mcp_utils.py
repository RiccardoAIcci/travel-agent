import os

from langchain_mcp_adapters.client import MultiServerMCPClient


def get_mcp_client() -> MultiServerMCPClient | None:
    url = os.getenv("RAIL_MCP_URL", "").strip()
    if not url:
        return None
    return MultiServerMCPClient({
        "12306-mcp": {"transport": "streamable_http", "url": url},
    })
