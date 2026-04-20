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

import os
import tkinter as tk
from datetime import datetime
from pathlib import Path

from sample_msix_app import (
    get_package_full_name,
    get_package_family_name,
    is_msix_package,
    get_appdata_dir
)


class App:
    APP_NAME = "Sample MSIX Application"

    def __init__(self):
        self.root = tk.Tk()

    def _build_ui(self):
        self.root.title(self.APP_NAME)
        self.root.geometry("600x400")

        tk.Label(
            self.root,
            text="Якщо ви це бачите —\nPython стартував успішно!",
            pady=10
        ).pack()

        self._add_label(f"• {is_msix_package() = }")
        self._add_label(f"• {get_package_full_name() = }")
        self._add_label(f"• {get_package_family_name() = }")
        self._add_label(f"• {get_appdata_dir() = }")

        test_btn = tk.Button(self.root, text="Тест файлу", command=self._on_test)
        test_btn.pack(pady=5)

        frame = tk.Frame(self.root)
        frame.pack(fill="both", expand=True, padx=10, pady=5)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")

        self.text_area = tk.Text(frame, yscrollcommand=scrollbar.set)
        self.text_area.pack(fill="both", expand=True)

        scrollbar.config(command=self.text_area.yview)

    def _add_label(self, text: str):
        tk.Label(
            self.root,
            text=text,
            padx=20,
            anchor='w',
        ).pack(fill='x')

    def _on_test(self):
        appdata_dir: str = get_appdata_dir()

        if not appdata_dir:
            self._print("Помилка: не вдалося визначити LocalAppData")
            return

        appdata_path = Path(appdata_dir)
        if not appdata_path.exists():
            appdata_path.mkdir()

        test_file = os.path.join(appdata_path, 'test.txt')

        if os.path.exists(test_file):
            with open(test_file, 'r', encoding='utf-8') as f:
                content = f.read()
            self._print(f"Прочитано з {test_file}:\n{content.strip()}")
        else:
            self._print(f"Файл не існує: {test_file}")

        new_value = f"test run: {datetime.now().time().isoformat()}\n"
        with open(test_file, 'a', encoding='utf-8') as f:
            f.write(new_value)
        self._print(f"Записано: {new_value.strip()}\n")

    def _print(self, text: str):
        self.text_area.insert(tk.END, text + '\n')
        self.text_area.see(tk.END)

    def run(self) -> None:
        self._build_ui()
        self.root.mainloop()


def run():
    App().run()


if __name__ == '__main__':
    run()
