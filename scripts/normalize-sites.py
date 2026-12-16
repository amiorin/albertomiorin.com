"""Normalize Hugo output for PocketContext's slashless directory routes."""
import json
import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

public = Path("public")
origin = "https://www.albertomiorin.com"
href = re.compile(r"""(\shref=)(["']?)([^\s"'>]+)\2""", re.IGNORECASE)
absolute = re.compile(re.escape(origin) + r"""(/[^\s"'<>?#]*?)/(?=["'<>?#\s])""")


def clean_url(value, directory):
    if value.startswith(("#", "?")):
        return value
    url = urlsplit(urljoin(origin + directory, value))
    if url.netloc != urlsplit(origin).netloc or url.scheme != "https":
        return value
    path = url.path.rstrip("/") or "/"
    if value.startswith(origin):
        return urlunsplit(url._replace(path=path))
    return urlunsplit(("", "", path, url.query, url.fragment))


for page in public.rglob("*.html"):
    directory = "/" + page.parent.relative_to(public).as_posix().strip(".")
    if not directory.endswith("/"):
        directory += "/"

    def replace_href(match):
        prefix, quote, value = match.groups()
        return prefix + quote + clean_url(value, directory) + quote

    html = href.sub(replace_href, page.read_text())
    page.write_text(absolute.sub(origin + r"\1", html))

for index in public.glob("*.search-data.json"):
    pages = json.loads(index.read_text())
    index.write_text(json.dumps({clean_url(k, "/"): v for k, v in pages.items()}))

for feed in public.rglob("*.xml"):
    feed.write_text(absolute.sub(origin + r"\1", feed.read_text()))
