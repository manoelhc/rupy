"""Check distribution filenames and package metadata against a release version."""

import argparse
import tarfile
from email.parser import BytesParser
from pathlib import Path
from zipfile import ZipFile

from packaging.utils import parse_sdist_filename, parse_wheel_filename
from packaging.version import Version


def artifact_versions(path: Path) -> tuple[Version, str | None]:
    """Read the version from a distribution filename and its embedded metadata."""
    if path.suffix == ".whl":
        _, filename_version, _, _ = parse_wheel_filename(path.name)
        with ZipFile(path) as archive:
            metadata_files = [
                name
                for name in archive.namelist()
                if name.endswith(".dist-info/METADATA")
            ]
            if len(metadata_files) != 1:
                raise ValueError(
                    f"{path.name}: expected exactly one wheel METADATA file"
                )
            metadata = archive.read(metadata_files[0])
    else:
        _, filename_version = parse_sdist_filename(path.name)
        with tarfile.open(path, "r:gz") as archive:
            metadata_path = f"{path.name.removesuffix('.tar.gz')}/PKG-INFO"
            source = archive.extractfile(metadata_path)
            if source is None:
                raise ValueError(f"{path.name}: missing source archive PKG-INFO")
            with source:
                metadata = source.read()

    return filename_version, BytesParser().parsebytes(metadata, headersonly=True).get(
        "Version"
    )


def main() -> None:
    """Fail before upload if the release artifacts are missing or misversioned."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", type=Version)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()

    archives = sorted(args.directory.glob("*.tar.gz"))
    wheels = sorted(args.directory.glob("*.whl"))
    if len(archives) != 1 or not wheels:
        parser.error("expected one source archive and at least one wheel")
    artifacts = [*archives, *wheels]
    if set(args.directory.iterdir()) != set(artifacts):
        parser.error("unexpected files in the release artifact directory")

    for path in artifacts:
        filename_version, metadata_version = artifact_versions(path)
        if (
            filename_version != args.version
            or not metadata_version
            or Version(metadata_version) != args.version
        ):
            parser.error(
                f"{path.name}: expected version {args.version}, "
                f"found filename version {filename_version} and metadata version {metadata_version}"
            )

    print(f"Verified one source archive and {len(wheels)} wheel(s) for {args.version}")


if __name__ == "__main__":
    main()
