#!/usr/bin/env python3
# Copyright (c) 2027 asaeppel4231 and forgejo_admin
# SPDX-License-Identifier: MIT

import http.server
import shutil
import socketserver
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = Path("/tmp/asaeppel-preview")
PORT = 8080


def build(use_minify: bool = False) -> None:
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True)

    # 1. Copy main page, subpages, and static assets
    shutil.copytree(ROOT / "web_assets/site/main", OUT_DIR, dirs_exist_ok=True)
    for folder in ("impressum", "datenschutz"):
        shutil.copytree(ROOT / "web_assets/site" / folder, OUT_DIR / folder)
    for folder in ("styles", "js", "wasm"):
        shutil.copytree(ROOT / "web_assets" / folder, OUT_DIR / folder)

    # 2. Render legal Markdown files via cmark and inject into <!-- CONTENT -->
    for page in ("impressum", "datenschutz"):
        md_file = ROOT / f"web_assets/legal/{page}.md"
        html_file = OUT_DIR / f"{page}/index.html"
        if md_file.exists() and html_file.exists():
            rendered = subprocess.check_output(
                ["cmark", "--unsafe", str(md_file)], text=True
            )
            tpl = html_file.read_text(encoding="utf-8")
            html_file.write_text(
                tpl.replace("<!-- CONTENT -->", rendered), encoding="utf-8"
            )

    # 3. Optionally minify output if installed and --minify is passed
    if use_minify and shutil.which("minify"):
        subprocess.run(["minify", "-r", "-o", f"{OUT_DIR}/", f"{OUT_DIR}/"], check=True)

    print(f"[build] Done -> {OUT_DIR}")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(OUT_DIR), **kwargs)

    def log_message(self, format, *args):
        pass  # Keep console clean while styling


def main() -> None:
    use_minify = "--minify" in sys.argv
    build(use_minify=use_minify)

    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), QuietHandler)
    httpd.timeout = 0.5

    print(f"[server] Listening on http://localhost:{PORT}")
    print("[watch]  Watching web_assets/ for changes (Ctrl+C to stop)...")

    def get_mtimes() -> dict[Path, float]:
        return {
            p: p.stat().st_mtime
            for p in (ROOT / "web_assets").rglob("*")
            if p.is_file()
        }

    last_state = get_mtimes()
    try:
        while True:
            httpd.handle_request()
            current_state = get_mtimes()
            if current_state != last_state:
                last_state = current_state
                try:
                    build(use_minify=use_minify)
                except Exception as exc:
                    print(f"[error] Build failed: {exc}")
    except KeyboardInterrupt:
        print("\n[server] Stopped.")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()

