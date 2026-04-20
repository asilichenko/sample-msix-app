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

from dotenv import load_dotenv

from scripts import (
    build_exe,
    build_msix,
    version,
    sign_msix
)
from scripts.build_config import Config

BUILD_CONFIG = "config/build_config.yaml"

ASSETS_PATH = Path('./Assets')
MANIFEST_TEMPLATE_PATH = Path('./packaging/msix/AppxManifest-template.xml')

BUILD_PATH = Path('./build')
DIST_PATH = Path('./dist')


def load_config() -> Config:
    print('> load config')

    load_dotenv()  # читає .env файл

    return Config.load(BUILD_CONFIG)


def run(cmd):
    print(f"> {' '.join(cmd)}")
    subprocess.run(cmd, check=True)


def clean():
    print('> clean all')

    if BUILD_PATH.exists():
        shutil.rmtree(BUILD_PATH)

    if DIST_PATH.exists():
        shutil.rmtree(DIST_PATH)

    BUILD_PATH.mkdir()
    DIST_PATH.mkdir()


def build():
    config: Config = load_config()

    exe_path: Path = build_exe.build(
        spec_template_path=Path('./packaging/pyinstaller/app.spec'),
        spec_path=Path('./build/app.spec'),
        exe_name=config.app.exe_name,
        main_py='../sample_msix_app/app.py',  # path from "build"
        build_path=BUILD_PATH,
        dist_path=DIST_PATH
    )

    _version = version.bump_version(Path("version.txt"))

    _package_path = BUILD_PATH / config.package.name
    _exe_path = DIST_PATH / config.app.exe_name

    msix_path: str = build_msix.build(
        make_appx_path_str=config.tools.makeappx,
        manifest_template_path=MANIFEST_TEMPLATE_PATH,
        package_name=config.package.name,
        publisher=config.package.publisher,
        version=_version,
        display_name=config.package.display_name,
        publisher_display_name=config.package.publisher_display_name,
        exe_display_name=config.app.exe_display_name,
        exe_description=config.app.exe_description,
        assets_path=ASSETS_PATH,
        exe_path=exe_path,
        build_path=BUILD_PATH,
        dist_path=DIST_PATH
    )

    sign_msix.sign_with_signtool(
        signtool_path_str=config.tools.signtool,
        msix_path_str=msix_path,
        cert_path_str=config.signing.cert_file,
        cert_password=config.signing.cert_password
    )


if __name__ == "__main__":
    clean()
    build()
