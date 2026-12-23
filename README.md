# Ruby Rehab — Bipolar Sober template migration

This is a template-only starter, not the finished Python generator. Copy templates/, static/ and routes.json into your Python project. Keep your existing build.py for our next lesson.

## Windows Git Bash: transfer images
From your new project, assuming that your Rails project is a sibling directory named bipolar_sober:

```bash
cp -a ../bipolar_sober/app/assets/images/. static/images/
```

Adjust the original directory name if needed. The original images were not included in the source ZIP. Preserve their names and case.

## The next lesson
Install Jinja2 with `python -m pip install jinja2` if needed.
Read routes.json as a JSON list. Each record contains a URL, a template path relative to templates/, and a dictionary of template variables (context). Use Jinja2 Environment with FileSystemLoader and select_autoescape, and render each route with **context. Output / as dist/index.html and /some/path as dist/some/path/index.html. Copy static/ to dist/static/ using shutil.copytree. Preview with python -m http.server 8000 --directory dist. Build.py intentionally not supplied: you will write it with ChatGPT.

## Migration notes
- All supplied site-facing page templates and IOP partials converted. Original content, classes and inline scripts retained.
- Original CSS declarations preserved except asset paths rewritten to /static/images/.
- Rails-only layout helpers and Turbo/Stimulus bootstrap imports removed. Original JS files are only framework scaffolding; inline scripts remain. Cloudflare analytics snippet retained as supplied.
- Original /sobriety and /toolbox/press-pause routes have no templates; listed in missing-routes.json rather than invented.
- Original Taoism spirituality template is empty and remains empty.
- /iop_essays/show previously depended on a week query parameter; static pages use /perspectives/essays/iop/week/1 through /12. This legacy query URL is not represented in the static route map; /iop_essays/index alias is included.
- Rails mailer layouts are not website pages and are omitted.
- Links use original paths; Python's local server may redirect to trailing slash automatically. Production host routing needs separate verification.
- The memoir source has an author review comment, retained in Jinja comment form. The migration does not validate its underlying quotations.
- No image assets available for visual verification. See verification.txt for actual checks.
