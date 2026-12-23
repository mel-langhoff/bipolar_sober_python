from pathlib import Path
from flask import Flask, send_from_directory, abort
from build import build

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"

app = Flask(__name__, static_folder=None)

if not (DIST / "index.html").exists():
    build()


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_page(path):
    target = DIST / path

    if target.is_dir():
        path = str(Path(path) / "index.html")
    elif not target.is_file():
        abort(404)

    return send_from_directory(DIST, path)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
