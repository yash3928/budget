# PLC AI Studio - Phase 5 Vision AI Connector (prototype)

## Included
- GitHub Pages frontend with explicit external-AI consent before sending images.
- Separate FastAPI backend; API key remains server-side.
- Images are held in request memory only by this app; not written to disk/database.
- OpenAI Responses API image input (`detail: original`) and `store: false`.
- JSON response with element candidates, logic analysis, questions, and limitations.

## Important status
This is an integration prototype, not a validated LS XGI ladder parser. Vision output can misread addresses, NO/NC contacts, symbols, branches, and network boundaries. It must not be used as PLC code or as sole evidence for changes. No XG5000 project generation, compile, simulation, PLC connection, or download is implemented.

## Run backend on Windows
1. Install Python 3.11+.
2. Open PowerShell in this folder and run:
   `py -m venv .venv`
   `.venv\\Scripts\\activate`
   `py -m pip install -r requirements.txt`
3. Copy `.env.example` to `.env`, set `OPENAI_API_KEY`, and set `ALLOWED_ORIGINS` to the exact GitHub Pages origin (e.g. `https://USERNAME.github.io`).
4. Set environment variables from `.env` (this minimal sample does not auto-load .env), or set them in PowerShell:
   `$env:OPENAI_API_KEY="..."`
   `$env:ALLOWED_ORIGINS="https://USERNAME.github.io,http://localhost:8000"`
5. Start: `uvicorn server:app --host 127.0.0.1 --port 8787`
6. For local frontend testing, serve the folder: `py -m http.server 8000` and open `http://localhost:8000`.
7. Check `http://127.0.0.1:8787/health`.

## Deployment note
GitHub Pages cannot run this Python API. The backend must run on a separate approved host with HTTPS and firewall/access controls. The frontend defaults to `http://localhost:8787`; edit `window.PLC_AI_API_URL` in `index.html` to the HTTPS backend URL before production use. Never place the API key in HTML, JavaScript, GitHub, or a public repository.

## Data and privacy
The frontend asks for explicit confirmation before sending selected images to the configured API server. The server does not persist uploaded image bytes locally and sends them to the OpenAI Responses API with `store:false`. This does not mean zero retention: API abuse-monitoring and other applicable data controls may still apply. Review the current OpenAI API data controls and obtain company approval before transmitting company images. Do not use this prototype with unapproved company material.

## Limits
- Up to 10 images, 10 MB each; PNG/JPEG/WEBP only.
- Model name is configurable with `OPENAI_MODEL`.
- No authentication/rate limiting is included; do not expose the backend publicly as-is.
- Add HTTPS, authentication, audit controls, request limits, and approved retention policy before multi-user deployment.
