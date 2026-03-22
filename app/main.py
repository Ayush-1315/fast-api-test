from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from .lifespan import life_span

from api.router import api_router

app=FastAPI(
    version="1.0.1",
    title="fast API tutorial",
    description="this is a description",
    lifespan=life_span
)

@app.get("/",response_class=HTMLResponse)
async def landing():
    """Landing page with links to health check and API docs."""
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>CES API</title>
    <style>
        body {{ font-family: system-ui, sans-serif; max-width: 42rem; margin: 3rem auto; padding: 0 1rem; }}
        h1 {{ font-weight: 600; }}
        ul {{ list-style: none; padding: 0; }}
        li {{ margin: 0.75rem 0; }}
        a {{ color: #2563eb; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        code {{ background: #f1f5f9; padding: 0.2em 0.4em; border-radius: 4px; }}
    </style>
</head>
<body>
    <h1>CES API</h1>
    <p>Server is running. Quick links:</p>
    <ul>
        <li><a href="/health">Health</a> — <code>GET /health</code> — Check server status</li>
        <li><a href="/docs">API docs (Swagger UI)</a> — <code>GET /docs</code> — Explore and try endpoints</li>
        <li><a href="/openapi.json">OpenAPI schema</a> — <code>GET /openapi.json</code> — Raw OpenAPI 3.0 JSON</li>
    </ul>
</body>
</html>"""


# How to access Headers

# @app.get("/get_headers")
# async def getHeaders(
#     accept:str=Header(None),
#     content_type:str=Header(None),
# )->dict:
#     headers={}
#     headers["accept"]=accept
#     headers["content_type"]=content_type
#     return headers
@app.get("/health")
async def health():
    return {"message":"server is running"}
app.include_router(api_router)