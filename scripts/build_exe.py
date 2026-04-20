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

import subprocess
from pathlib import Path


def render_spec(
        spec_template_path: Path,
        spec_path: Path,
        main_py: str,
        exe_name: str,
        icon: str = '') -> None:
    spec_text = spec_template_path.read_text()

    spec_text = (spec_text
                 .replace('{{EXE_NAME}}', exe_name)
                 .replace('{{MAIN_PY}}', main_py)
                 .replace('{{ICON}}', icon)
                 )

    spec_path.write_text(spec_text)


def make_exe(
        spec_path: Path,
        build_path: Path,
        dist_path: Path) -> None:
    subprocess.run([
        'pyinstaller',
        '--clean',  # Clean PyInstaller cache and remove temporary files before building.
        '--workpath=' + str(build_path),
        # Where to put all the temporary work files, .log, .pyz and etc. (default: ./build)
        '--distpath=' + str(dist_path),  # Where to put the bundled app (default: ./dist)
        str(spec_path)
    ])


def build(*,
          spec_template_path: Path,
          spec_path: Path,
          exe_name: str,
          main_py: str,
          icon: str = '',
          build_path: Path,
          dist_path: Path) -> Path:
    print('> building exe')

    render_spec(
        spec_template_path=spec_template_path,
        spec_path=spec_path,
        exe_name=exe_name,
        main_py=main_py,
        icon=icon)

    make_exe(
        spec_path=spec_path,
        build_path=build_path,
        dist_path=dist_path
    )

    return dist_path / exe_name


if __name__ == '__main__':
    _spec_path = Path('../build/app.spec')
    _main_py = '../sample_msix_app/app.py'
    _exe_name = 'My App.exe'

    _build_path = Path('../build')
    _dist_path = Path('../dist')

    _build_path.mkdir(exist_ok=True)
    _dist_path.mkdir(exist_ok=True)

    render_spec(
        spec_template_path=Path('../packaging/pyinstaller/app.spec'),
        spec_path=_spec_path,
        main_py=_main_py,
        exe_name=_exe_name)

    make_exe(
        spec_path=_spec_path,
        build_path=_build_path,
        dist_path=_dist_path
    )
