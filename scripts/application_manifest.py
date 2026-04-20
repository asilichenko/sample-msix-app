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

from pathlib import Path

MANIFEST_NAME = 'AppxManifest.xml'


def render_manifest(*,
                    manifest_template_path: Path,
                    name,
                    publisher,
                    display_name,
                    version,
                    publisher_display_name,
                    executable,
                    exe_display_name,
                    exe_description,
                    output_path: Path):
    template = manifest_template_path.read_text()

    result = (template
              .replace("{{NAME}}", name)
              .replace("{{PUBLISHER}}", publisher)
              .replace("{{VERSION}}", version)
              .replace("{{DISPLAY_NAME}}", display_name)
              .replace("{{PUBLISHER_DISPLAY_NAME}}", publisher_display_name)
              .replace("{{EXECUTABLE}}", executable)
              .replace("{{EXE_DISPLAY_NAME}}", exe_display_name)
              .replace("{{EXE_DESCRIPTION}}", exe_description)
              )

    (output_path / MANIFEST_NAME).write_text(result)


if __name__ == '__main__':
    render_manifest(
        manifest_template_path=Path('../packaging/msix/AppxManifest-template.xml'),
        name="Package Name",
        publisher="Publisher",
        version="1.0.0.0",
        display_name="Display Name",
        publisher_display_name="Publisher Display Name",
        executable="Exe File Name",
        exe_display_name="Exe Display Name",
        exe_description="Exe Description",
        output_path=Path('../build')
    )
