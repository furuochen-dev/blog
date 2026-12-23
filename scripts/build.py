"""Assemble the public Pages files from a blog checkout and a book checkout."""
import argparse
from pathlib import Path
from shutil import copyfile

BLOG = Path(__file__).resolve().parents[1]
BOOK = BLOG.parent / "guangyun"
BOOK_PATH = Path("chinese/guangyun")
READER = "廣韻靜嘉堂藏本.html"


def public_files(book):
    for path in BLOG.iterdir():
        if path.name == "CNAME" or path.suffix in {".html", ".css"}:
            yield path, Path(path.name)
    for folder, suffixes in (
        ("english", {".html", ".png", ".pdf"}),
        ("chinese", {".html", ".js"}),
    ):
        for path in (BLOG / folder).rglob("*"):
            if path.is_file() and path.suffix in suffixes:
                yield path, path.relative_to(BLOG)

    for name in (READER, "廣韻.txt", "排版.css"):
        yield book / name, BOOK_PATH / name
    yield book / READER, BOOK_PATH / "index.html"
    for path in (book / "字体").iterdir():
        if path.suffix in {".txt", ".md"}:
            yield path, BOOK_PATH / "字体" / path.name


def build(site, book):
    # Only write to a fresh directory. A stale file must never enter the artifact.
    site.mkdir()
    for source, relative in public_files(book):
        if source.is_symlink() or not source.is_file() or not source.stat().st_size:
            raise ValueError(f"Expected a nonempty regular file: {source}")
        dest = site / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        copyfile(source, dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--book", type=Path, default=BOOK)
    args = parser.parse_args()
    build(args.output, args.book)
