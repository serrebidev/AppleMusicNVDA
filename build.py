"""Build the installable add-on using only Python's standard library."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import hashlib
import re


def changelog_for(root, version):
    """Return the CHANGELOG.md section for version.

    The Add-on Store shows the manifest changelog as the version's What's new,
    so the packaged manifest carries the same text as the changelog section.
    """
    text = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    match = re.search(
        rf"^## Changes in {re.escape(version)}\n(.*?)(?=^## |\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    if match is None:
        raise SystemExit(f"CHANGELOG.md has no '## Changes in {version}' section")
    changelog = match.group(1).strip()
    assert '"""' not in changelog
    return changelog


def build():
    root = Path(__file__).resolve().parent
    source = root / "addon"
    manifest = (source / "manifest.ini").read_text(encoding="utf-8")
    version = re.search(r"^version = ([\d.]+)$", manifest, re.MULTILINE).group(1)
    lines = manifest.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("version = "):
            lines.insert(index + 1, f'changelog = """{changelog_for(root, version)}"""')
            break
    packaged_manifest = "\n".join(lines) + "\n"
    output = root / "dist" / f"AppleMusic-{version}.nvda-addon"
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
                if path.name == "manifest.ini" and path.parent == source:
                    continue
                archive.write(path, path.relative_to(source).as_posix())
        archive.writestr("manifest.ini", packaged_manifest)
        archive.write(root / "LICENSE", "LICENSE")
    with ZipFile(output) as archive:
        assert archive.testzip() is None
        assert {"manifest.ini", "appModules/applemusic.py", "doc/en/readme.html", "LICENSE"} <= set(archive.namelist())
        assert archive.read("manifest.ini").decode("utf-8") == packaged_manifest
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(output.suffix + ".sha256").write_text(f"{digest}  {output.name}\n", encoding="ascii")
    print(output)
    print(f"SHA256: {digest}")


if __name__ == "__main__":
    build()
