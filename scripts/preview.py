"""Serve the blog and sibling project builds on loopback or a private LAN."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from ipaddress import IPv4Address, IPv4Network
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from build import BLOG, BOOK, public_files

ENGINE = BLOG.parent / "katsuji" / "dist"
PRIVATE = tuple(map(IPv4Network, ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")))


def local_address(ip):
    return ip.is_loopback or any(ip in network for network in PRIVATE)


def link(source, target):
    target.symlink_to(source.resolve(strict=True))


def assemble(site):
    for path, relative in public_files(BOOK):
        dest = site / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        if path.parent != BLOG / "chinese" or path.suffix != ".html":
            link(path, dest)
            continue
        html = re.sub(r"https://cdn\.jsdelivr\.net/npm/katsuji@[^/]+/dist/",
                      "/chinese/", path.read_text(encoding="utf-8"))
        dest.write_text(html, encoding="utf-8")
    for name in ("katsuji.js", "katsuji.css"):
        link(ENGINE / name, site / "chinese" / name)


class PreviewServer(ThreadingHTTPServer):
    def verify_request(self, request, client_address):
        return local_address(IPv4Address(client_address[0]))


class PreviewHandler(SimpleHTTPRequestHandler):
    timeout = 15

    def list_directory(self, path):
        self.send_error(404)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bind", type=IPv4Address, default="127.0.0.1")
    host = parser.parse_args().bind
    if not local_address(host):
        parser.error("Use a loopback or private LAN address.")

    with TemporaryDirectory() as directory:
        assemble(Path(directory))
        handler = partial(PreviewHandler, directory=directory)
        with PreviewServer((str(host), 4188), handler) as server:
            print(f"http://{host}:4188/chinese/", flush=True)
            server.serve_forever()
