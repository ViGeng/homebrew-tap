"""Verify a PDFPair release before changing the version and checksum in its cask."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, build_opener


CASK = Path(__file__).resolve().parents[1] / "Casks" / "pdfpair.rb"
RELEASES = "https://api.github.com/repos/ViGeng/pdfpair/releases"
DOWNLOADS = "https://github.com/ViGeng/pdfpair/releases/download"


class HTTPSRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlsplit(newurl)
        if target.scheme != "https" or target.hostname not in {
            "github.com",
            "api.github.com",
            "release-assets.githubusercontent.com",
            "objects.githubusercontent.com",
        }:
            raise ValueError("The release download redirected outside GitHub HTTPS.")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url):
    return build_opener(HTTPSRedirects).open(url, timeout=30)


def version(tag):
    if not re.fullmatch(r"v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", tag):
        raise ValueError("PDFPair requires a stable vX.Y.Z tag.")
    return tuple(map(int, tag[1:].split(".")))


def verified_checksum(tag):
    with fetch(f"{DOWNLOADS}/{tag}/SHA256SUMS") as response:
        checksums = {}
        for line in response.read().decode("utf-8").splitlines():
            match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._-]+)", line)
            if not match or match[2] in checksums:
                raise ValueError("The release manifest has a malformed or duplicate entry.")
            checksums[match[2]] = match[1]
    if "PDFPair.zip" not in checksums:
        raise ValueError("The release manifest omits PDFPair.zip.")

    digest = hashlib.sha256()
    with fetch(f"{DOWNLOADS}/{tag}/PDFPair.zip") as response:
        for block in iter(lambda: response.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != checksums["PDFPair.zip"]:
        raise ValueError("The ZIP checksum differs from the release manifest.")
    return digest.hexdigest()


def update(requested_tag=None):
    if requested_tag is not None:
        version(requested_tag)
    endpoint = f"tags/{requested_tag}" if requested_tag else "latest"
    with fetch(f"{RELEASES}/{endpoint}") as response:
        release = json.load(response)
    tag = release["tag_name"]
    if release["draft"] is not False or release["prerelease"] is not False:
        raise ValueError("The release must be published and stable.")
    if requested_tag and tag != requested_tag:
        raise ValueError("The release tag differs from the requested tag.")
    new = version(tag)
    if new < (1, 1, 0):
        raise ValueError("PDFPair requires v1.1.0 or later.")

    if CASK.is_symlink() or not CASK.is_file():
        raise ValueError("The PDFPair cask must be a regular file.")
    source = CASK.read_bytes().decode("utf-8")
    if not source.startswith('cask "pdfpair" do\n'):
        raise ValueError("The PDFPair cask header is missing.")
    lines = source.splitlines(keepends=True)
    fields = [i for i, line in enumerate(lines) if re.match(r"[ \t]*(?:version|sha256)\b", line)]
    if len(fields) != 2:
        raise ValueError("The cask must contain one version and one SHA-256 checksum.")
    version_line, checksum_line = fields
    current = re.fullmatch(r'  version "([0-9.]+)"\n', lines[version_line])
    checksum = re.fullmatch(r'  sha256 "([0-9a-f]{64})"\n', lines[checksum_line])
    if not current or not checksum:
        raise ValueError("The version or checksum line has an unexpected format.")
    old = version("v" + current[1])
    old_digest = checksum[1]
    if (old == (0, 0, 0)) != (old_digest == "0" * 64):
        raise ValueError("Only a bootstrap cask may use a placeholder version or checksum.")
    if new < old:
        raise ValueError("The release would downgrade PDFPair.")
    digest = verified_checksum(tag)
    if new == old:
        if old_digest != digest:
            raise ValueError("The published ZIP changed without a version bump.")
        print(f"The cask already matches PDFPair {tag}.")
        return

    lines[version_line] = f'  version "{tag[1:]}"\n'
    lines[checksum_line] = f'  sha256 "{digest}"\n'
    CASK.write_bytes("".join(lines).encode("utf-8"))
    print(f"The cask now matches PDFPair {tag}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", nargs="?", help="Pin a stable tag instead of checking the latest release.")
    update(parser.parse_args().tag)
