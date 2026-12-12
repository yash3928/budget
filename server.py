from __future__ import annotations
import json, mimetypes, os, sqlite3, uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse, unquote
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from email.parser import BytesParser
from email.policy import default

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
STORAGE = ROOT / "storage"
STORAGE.mkdir(exist_ok=True)
DB = ROOT / "plc_studio.sqlite3"
MAX_UPLOAD = 200 * 1024 * 1024
ALLOWED = {".xgp", ".prg", ".gdv", ".cfg", ".zip", ".pdf", ".csv", ".txt", ".xml"}

def connect():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    with connect() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS projects(
            id TEXT PRIMARY KEY, name TEXT NOT NULL, model TEXT NOT NULL,
            created_at TEXT NOT NULL)""")
        c.execute("""CREATE TABLE IF NOT EXISTS files(
            id TEXT PRIMARY KEY, project_id TEXT NOT NULL, original_name TEXT NOT NULL,
            stored_name TEXT NOT NULL, size INTEGER NOT NULL, uploaded_at TEXT NOT NULL,
            FOREIGN KEY(project_id) REFERENCES projects(id))""")

class Handler(BaseHTTPRequestHandler):
    server_version = "PLC-AI-Studio/0.1"
    def send_json(self, data, status=200):
        body=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(body))); self.send_header("Access-Control-Allow-Origin","*")
        self.send_header("Access-Control-Allow-Headers","Content-Type")
        self.send_header("Access-Control-Allow-Methods","GET,POST,OPTIONS")
        self.end_headers(); self.wfile.write(body)
    def do_OPTIONS(self):
        self.send_response(204); self.send_header("Access-Control-Allow-Origin","*")
        self.send_header("Access-Control-Allow-Headers","Content-Type")
        self.send_header("Access-Control-Allow-Methods","GET,POST,OPTIONS"); self.end_headers()
    def do_GET(self):
        path=urlparse(self.path).path
        if path=="/api/health": return self.send_json({"status":"ok","stage":"phase-1-project-storage"})
        if path=="/api/projects":
            with connect() as c:
                rows=c.execute("SELECT * FROM projects ORDER BY created_at DESC").fetchall()
                result=[]
                for p in rows:
                    fs=c.execute("SELECT id,original_name,size,uploaded_at FROM files WHERE project_id=? ORDER BY uploaded_at DESC",(p["id"],)).fetchall()
                    result.append({**dict(p),"files":[dict(f) for f in fs]})
            return self.send_json(result)
        if path.startswith("/api/files/") and path.endswith("/download"):
            fid=path.split("/")[-2]
            with connect() as c: f=c.execute("SELECT * FROM files WHERE id=?",(fid,)).fetchone()
            if not f: return self.send_json({"error":"file_not_found"},404)
            fp=STORAGE/f["stored_name"]
            if not fp.exists(): return self.send_json({"error":"stored_file_missing"},404)
            data=fp.read_bytes()
            self.send_response(200); self.send_header("Content-Type","application/octet-stream")
            safe=f["original_name"].replace('"','')
            self.send_header("Content-Disposition",f'attachment; filename="{safe}"')
            self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data); return
        if path=="/" or path=="/index.html":
            data=(WEB/"index.html").read_bytes()
            self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8")
            self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data); return
        return self.send_json({"error":"not_found"},404)
    def do_POST(self):
        path=urlparse(self.path).path
        length=int(self.headers.get("Content-Length","0"))
        if length>MAX_UPLOAD+1024*1024: return self.send_json({"error":"upload_too_large"},413)
        raw=self.rfile.read(length)
        if path=="/api/projects":
            try: payload=json.loads(raw or b"{}")
            except Exception: return self.send_json({"error":"invalid_json"},400)
            name=str(payload.get("name","")).strip(); model=str(payload.get("model","LS XGI")).strip()
            if not name: return self.send_json({"error":"name_required"},400)
            pid=str(uuid.uuid4()); now=datetime.now(timezone.utc).isoformat()
            with connect() as c: c.execute("INSERT INTO projects VALUES(?,?,?,?)",(pid,name,model,now))
            return self.send_json({"id":pid,"name":name,"model":model,"created_at":now,"files":[]},201)
        if path.startswith("/api/projects/") and path.endswith("/files"):
            pid=path.split("/")[-2]
            with connect() as c: exists=c.execute("SELECT id FROM projects WHERE id=?",(pid,)).fetchone()
            if not exists: return self.send_json({"error":"project_not_found"},404)
            content_type=self.headers.get("Content-Type","")
            if "multipart/form-data" not in content_type: return self.send_json({"error":"multipart_required"},400)
            envelope=(f"Content-Type: {content_type}\r\nMIME-Version: 1.0\r\n\r\n").encode()+raw
            msg=BytesParser(policy=default).parsebytes(envelope)
            part=next((x for x in msg.iter_parts() if x.get_content_disposition()=="form-data" and x.get_param("name",header="content-disposition")=="file"),None)
            if part is None: return self.send_json({"error":"file_field_required"},400)
            filename=Path(part.get_filename() or "upload.bin").name
            ext=Path(filename).suffix.lower()
            if ext not in ALLOWED: return self.send_json({"error":"unsupported_extension","allowed":sorted(ALLOWED)},415)
            blob=part.get_payload(decode=True) or b""
            if len(blob)>MAX_UPLOAD: return self.send_json({"error":"upload_too_large"},413)
            fid=str(uuid.uuid4()); stored=f"{fid}{ext}"; (STORAGE/stored).write_bytes(blob)
            now=datetime.now(timezone.utc).isoformat()
            with connect() as c: c.execute("INSERT INTO files VALUES(?,?,?,?,?,?)",(fid,pid,filename,stored,len(blob),now))
            return self.send_json({"id":fid,"project_id":pid,"original_name":filename,"size":len(blob),"uploaded_at":now},201)
        return self.send_json({"error":"not_found"},404)
    def log_message(self, fmt, *args):
        print("%s - %s"%(self.address_string(),fmt%args))

if __name__=="__main__":
    init_db()
    print("PLC AI Studio Phase 1: http://127.0.0.1:8000")
    print("Local test server only. Do not expose publicly before authentication and TLS are configured.")
    ThreadingHTTPServer(("127.0.0.1",8000),Handler).serve_forever()
