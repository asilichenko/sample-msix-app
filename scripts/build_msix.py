#  MIT License
#
#  Copyright (c) 2026 Oleksii Sylichenko
#
#  Permission is hereby granted, free of charge, to any person obtaining a copy
#  of this software and associated documentation files (the "Software"), to deal
#  in the Software without restriction, including without limitation the rights
#  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
#  copies of the Software, and to permit persons to whom the Software is
#  furnished to do so, subject to the following conditions:
#
#  The above copyright notice and this permission notice shall be included in all
#  copies or substantial portions of the Software.
#
#  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#  SOFTWARE.

import shutil
import subprocess
from pathlib import Path

from scripts import application_manifest
from scripts.publisher_hash import calculate_publisher_hash

ARCH = 'x64'
RESOURCE_ID = ''


def prepare_package(*,
                    manifest_template_path: Path,
                    package_name: str,
                    publisher: str,
                    version: str,
                    display_name: str,
                    publisher_display_name: str,
                    exe_display_name: str,
                    exe_description: str,
                    build_path: Path,
                    exe_path: Path,
                    assets_path: Path,
                    ):
    package_path = build_path / package_name
    if package_path.exists():
        shutil.rmtree(package_path)
    package_path.mkdir(parents=True)

    application_manifest.render_manifest(
        manifest_template_path=manifest_template_path,
        name=package_name,
        publisher=publisher,
        version=version,
        display_name=display_name,
        publisher_display_name=publisher_display_name,
        executable=exe_path.name,
        exe_display_name=exe_display_name,
        exe_description=exe_description,
        output_path=package_path
    )

    shutil.copyfile(exe_path, package_path / exe_path.name)

    shutil.copytree(assets_path, package_path / assets_path.name)


def create_msix(*,
                make_appx_path_str: str,
                pack_name: str,
                version: str,
                publisher_hash: str,
                build_path: Path,
                dist_path: Path) -> str:
    # [Name]_[Version]_[Architecture]_[ResourceId]_[PublisherHash]
    msix_file_name = f'{pack_name}_{version}_{ARCH}_{RESOURCE_ID}_{publisher_hash}'
    msix_output_path = str(dist_path / msix_file_name) + ".msix"

    result = subprocess.run([
        make_appx_path_str,
        "pack",
        "/o",  # overwrite
        "/d", str(build_path / pack_name),
        "/p", msix_output_path
    ], check=True)

    if result.returncode != 0:
        raise RuntimeError(f"MSIX failed.\n\n{result.stdout}\n{result.stderr}")

    print("✅ build успішно")

    return msix_output_path


def build(*,
          make_appx_path_str: str,
          manifest_template_path: Path,
          package_name: str,
          publisher: str,
          version: str,
          display_name: str,
          publisher_display_name: str,
          exe_display_name: str,
          exe_description: str,
          assets_path: Path,
          exe_path: Path,
          build_path: Path,
          dist_path: Path
          ) -> str:
    print('> building MSIX')

    prepare_package(
        manifest_template_path=manifest_template_path,
        package_name=package_name,
        publisher=publisher,
        version=version,
        display_name=display_name,
        publisher_display_name=publisher_display_name,
        exe_display_name=exe_display_name,
        exe_description=exe_description,
        build_path=build_path,
        assets_path=assets_path,
        exe_path=exe_path
    )

    pub_hash: str = calculate_publisher_hash(publisher)

    return create_msix(
        make_appx_path_str=make_appx_path_str,
        pack_name=package_name,
        version=version,
        publisher_hash=pub_hash,
        build_path=build_path,
        dist_path=dist_path
    )


if __name__ == '__main__':
    _package_name = 'Publisher.PackageName'
    _display_name = "Package Display Name"
    _version = "1.0.0.0"

    _publisher = "CN=Publisher"
    _publisher_display_name = "Publisher Display Name"

    _exe_display_name = "EXE display name"
    _exe_description = "EXE description"
    _build_path = Path(f'../build')
    _dist_path = Path(f'../dist')
    _assets_path = Path('../Assets')
    _exe_path = Path("../dist/My App.exe")

    _make_appx_path_str = r"C:\Program Files (x86)\Windows Kits\10\App Certification Kit\MakeAppx.exe"
    _manifest_template_path = Path('../packaging/msix/AppxManifest-template.xml')

    prepare_package(
        manifest_template_path=_manifest_template_path,
        package_name=_package_name,
        publisher=_publisher,
        version=_version,
        display_name=_display_name,
        publisher_display_name=_publisher_display_name,
        exe_display_name=_exe_display_name,
        exe_description=_exe_description,
        build_path=_build_path,
        assets_path=_assets_path,
        exe_path=_exe_path
    )

    _pub_hash: str = calculate_publisher_hash(_publisher)

    create_msix(
        make_appx_path_str=_make_appx_path_str,
        pack_name=_package_name,
        version=_version,
        publisher_hash=_pub_hash,
        build_path=_build_path,
        dist_path=_dist_path
    )

    _version = '2.0.0.0'
    print('=' * 60)
    print('test build()')

    build(
        make_appx_path_str=_make_appx_path_str,
        manifest_template_path=_manifest_template_path,
        package_name=_package_name,
        publisher=_publisher,
        version=_version,
        display_name=_display_name,
        publisher_display_name=_publisher_display_name,
        exe_display_name=_exe_display_name,
        exe_description=_exe_description,
        assets_path=_assets_path,
        exe_path=_exe_path,
        build_path=_build_path,
        dist_path=_dist_path
    )
