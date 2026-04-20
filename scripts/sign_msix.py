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

SIGN_TIMESTAMP_URL = "http://timestamp.digicert.com"


def sign_with_signtool(*,
                       signtool_path_str: str,
                       msix_path_str: str,
                       cert_path_str: str,
                       cert_password: str
                       ) -> None:
    """
    Підписання пакета.
    Якщо видає помилку, то можливо Publisher з маніфесту не співпадає з Publisher з сертифікату,
    або сертифікат не було додано до довірених, або було додано до локального користувача, а не комп'ютера
    Перевірити наявність сертифіката - certlm.msc
    Довірені кореневі центри / Certificates /
    """

    print('> signing MSIX')

    cmd = [
        signtool_path_str, "sign",
        "/fd", "SHA256",
        "/f", cert_path_str,
        "/p", cert_password,
        "/tr", SIGN_TIMESTAMP_URL,
        "/td", "SHA256",
        msix_path_str,
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Не вдалося підписати пакет.\n\n{result.stdout}\n{result.stderr}")

    print("✅ Підписано успішно")


if __name__ == '__main__':
    SIGNTOOL_PATH = r"C:\Program Files (x86)\Windows Kits\10\App Certification Kit\signtool.exe"
    CERT_FILE = r"C:\cert\Publisher.pfx"
    CERT_PASSWORD = "0"

    PACKAGE_FILE_NAME = "Publisher.PackageName_1.0.0.0_x64__zjr0dfhgjwvde.msix"

    DIST_PATH = Path('../dist')

    sign_with_signtool(
        signtool_path_str=SIGNTOOL_PATH,
        msix_path_str=str(DIST_PATH / PACKAGE_FILE_NAME),
        cert_path_str=CERT_FILE,  # .pfx файл
        cert_password=CERT_PASSWORD,
    )
