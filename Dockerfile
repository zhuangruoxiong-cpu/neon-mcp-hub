# Neon B2B Live Open-Data MCP Server — minimal zero-dependency stdio image
# Designed for Glama.ai automated MCP introspection, Claude Desktop, and Cursor.

FROM python:3.12-slim

WORKDIR /app

COPY neon_mcp_server.py /app/neon_mcp_server.py

# Unbuffered stdout is required for newline-delimited JSON-RPC over stdio
ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python3", "-u", "/app/neon_mcp_server.py"]
