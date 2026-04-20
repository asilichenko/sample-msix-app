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

import ctypes
from ctypes import wintypes
from typing import Optional

ERROR_INSUFFICIENT_BUFFER = 122


def get_package_full_name() -> Optional[str]:
    """Повертає Package Full Name для MSIX застосунку."""
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    func = kernel32.GetCurrentPackageFullName
    func.restype = wintypes.LONG
    func.argtypes = [ctypes.POINTER(wintypes.UINT), ctypes.c_wchar_p]

    length = wintypes.UINT(0)
    if func(ctypes.byref(length), None) == 15700:
        return None

    buf = ctypes.create_unicode_buffer(length.value)
    func(ctypes.byref(length), buf)
    return buf.value


def get_package_family_name() -> Optional[str]:
    """Повертає PackageFamilyName для MSIX застосунку."""
    buf_len = ctypes.c_uint32(0)
    ret = ctypes.windll.kernel32.GetCurrentPackageFamilyName(
        ctypes.byref(buf_len), None
    )
    if ret not in (0, ERROR_INSUFFICIENT_BUFFER):
        return None

    buf = ctypes.create_unicode_buffer(buf_len.value)
    ret = ctypes.windll.kernel32.GetCurrentPackageFamilyName(
        ctypes.byref(buf_len), buf
    )
    if ret != 0:
        return None

    return buf.value


def is_msix_package() -> bool:
    """Повертає True якщо застосунок запущено з MSIX пакету."""
    buf_len = ctypes.c_uint32(0)
    ret = ctypes.windll.kernel32.GetCurrentPackageFamilyName(
        ctypes.byref(buf_len), None
    )
    return ret in (0, ERROR_INSUFFICIENT_BUFFER)


if __name__ == '__main__':
    print(f'{get_package_full_name() = }')
    print(f'{get_package_family_name() = }')
    print(f'{is_msix_package() = }')
