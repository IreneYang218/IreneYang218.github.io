"""Check the rendered site for broken local links and public résumé files."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class SitePage(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicate_ids = set()
        self.references = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        element_id = attributes.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicate_ids.add(element_id)
            self.ids.add(element_id)

        if tag in {"a", "link"} and attributes.get("href"):
            self.references.append(attributes["href"])
        if tag in {"img", "script"} and attributes.get("src"):
            self.references.append(attributes["src"])


def check_site(root):
    errors = []
    pages = {path.relative_to(root).as_posix(): SitePage(path.read_text(encoding="utf-8"))
             for path in root.rglob("*.html")}

    for path, required_ids in {
        "index.html": {"aboutme", "selected-work", "writing"},
        "archive/index.html": {"skills", "ml", "nlp", "ds", "earlier-research"},
        "work/index.html": {"selected-work-title"},
        "writing/index.html": {"articles-title"},
    }.items():
        if path not in pages:
            errors.append(f"Missing required page: {path}")
        elif required_ids - pages[path].ids:
            errors.append(f"{path}: missing IDs {', '.join(sorted(required_ids - pages[path].ids))}")

    for path, page in pages.items():
        for element_id in sorted(page.duplicate_ids):
            errors.append(f"{path}: duplicate ID #{element_id}")

        for reference in page.references:
            target = urlsplit(urljoin(f"/{path}", reference))
            if target.scheme or target.netloc:
                continue
            output_path = unquote(target.path).lstrip("/")
            if (root / output_path).is_dir():
                output_path = f"{output_path.rstrip('/')}/index.html".lstrip("/")
            if not (root / output_path).is_file():
                errors.append(f"{path}: missing local target {reference}")
            elif target.fragment and output_path in pages:
                if unquote(target.fragment) not in pages[output_path].ids:
                    errors.append(f"{path}: missing anchor {reference}")

    for path in root.rglob("*.pdf"):
        if any(word in path.name.lower() for word in ("resume", "résumé")):
            errors.append(f"Unexpected résumé in site output: {path.relative_to(root)}")

    return len(pages), errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, nargs="?", default=Path("_site"))
    count, errors = check_site(parser.parse_args().site)
    if errors:
        print("\n".join(errors))
        return 1

    print(f"Checked {count} HTML pages, internal links, and assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
