import json
import shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape


# Project directories
ROOT = Path(__file__).resolve().parent

ROUTES_FILE = ROOT / "routes.json"
TEMPLATES_DIR = ROOT / "templates"
STATIC_DIR = ROOT / "static"
OUTPUT_DIR = ROOT / "frontend"


# Configure Jinja2
env = Environment(
    loader=FileSystemLoader(TEMPLATES_DIR),
    autoescape=select_autoescape(["html"])
)


# Load the route map
def load_routes():
    with ROUTES_FILE.open(encoding="utf-8") as file:
        return json.load(file)


# Convert a template into HTML
def render_page(route):
    template = env.get_template(route["template"])

    return template.render(**route["context"])


# Generate an individual webpage
def generate_page(route):
    html = render_page(route)

    output_path = OUTPUT_DIR / route["url"].strip("/") / "index.html"

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path.write_text(html, encoding="utf-8")

    print(f"Generated: {route['url']}")


# Build the entire website
def build():
    routes = load_routes()

    OUTPUT_DIR.mkdir(exist_ok=True)

    for route in routes:
        generate_page(route)

    shutil.copytree(
        STATIC_DIR,
        OUTPUT_DIR / "static",
        dirs_exist_ok=True
    )

    print(f"\nSuccessfully generated {len(routes)} pages!")


# Entry point
if __name__ == "__main__":
    build()