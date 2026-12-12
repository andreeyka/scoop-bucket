"""Sync AgyGate with the latest stable GitHub release."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

REPO = "andreeyka/agygate"


def download(tag, asset):
    return subprocess.check_output([
        "gh", "release", "download", tag, "-R", REPO, "-p", asset, "-O", "-"
    ])


def verified_hash(tag, platform, sums):
    name = f"agygate-{tag}-{platform}"
    data = download(tag, name)
    digest = hashlib.sha256(data).hexdigest()
    if [digest, name] not in sums:
        raise ValueError(f"Checksum mismatch for {name}")
    return digest


def version_tuple(version):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError(f"Expected a stable version, got {version!r}")
    return tuple(map(int, version.split(".")))


def update():
    tag = subprocess.check_output(
        ["gh", "api", f"repos/{REPO}/releases/latest", "--jq", ".tag_name"], text=True
    ).strip()
    version = tag.removeprefix("v")
    path = Path("bucket/agygate.json")
    manifest = json.loads(path.read_text())
    if version_tuple(version) <= version_tuple(manifest["version"]):
        return

    sums = [line.split() for line in download(tag, "SHA256SUMS").decode().splitlines()]
    digest = verified_hash(tag, "windows-amd64.zip", sums)
    url = manifest["autoupdate"]["architecture"]["64bit"]["url"]
    manifest["version"] = version
    manifest["architecture"]["64bit"] = {
        "url": url.replace("$version", version),
        "hash": digest,
    }
    path.write_text(json.dumps(manifest, indent=4) + "\n")


if __name__ == "__main__":
    update()
