# Python to MSIX: Pipeline Lab

Цей проєкт є практичним посібником із перетворення простого Python-скрипта
exe-файл, який можна запустити, а потім запакувати його в MSIX-інсталяційний пакет Windows
підписаний самопідписаним PFX-сертифікатом.

Головна мета — автоматизація процесу збірки за допомогою скриптів та конфігураційних файлів YAML.

## 🚀 Етапи конвеєра

Проєкт реалізує наступний ланцюжок:

- Python Script: Основна логіка (GUI-вікно).
- PyInstaller: Компіляція скрипта у виконуваний файл (.exe).
- MSIX Packaging: Пакування .exe та необхідних ресурсів у контейнер MSIX.
- Signing: Підписання пакета сертифікатом PFX для успішного встановлення в системі.

## PFX-сертифікат

Створити власний PFX-сертифікат можна за допомогою PowerShell-скрипта -
"[scripts/create_cert.ps1](scripts/create_cert.ps1)"

## 📂 Структура проєкту

- [sample_msix_app/app.py](sample_msix_app/app.py) — вхідна точка програми (Tkinter вікно).
- [config/build_config.yaml](config/build_config.yaml) — параметри збірки: назва додатка, метаінформація MSIX-пакета,
  налаштування сертифіката.
- [scripts/](scripts/) — набір скриптів для автоматизації (build, package, sign).
- [Assets/](Assets/) — іконки та ресурси для маніфесту Windows.

## 🛠 Попередня підготовка

Для роботи знадобляться:

- Python 3.x та встановлений pyinstaller.
- Windows SDK (зокрема утиліти MakeAppx.exe та SignTool.exe).
- PFX Сертифікат (самопідписаний для локального тестування).

## ⚙️ Налаштування (build_config.yaml)

Всі параметри збірки винесені в окремий файл для зручності.

Перейменуйте "[config/build_config.yaml.sample](config/build_config.yaml.sample)" в `config/build_config.yaml`

## 🏗 Процес збірки

Можна запустити [build.py](build.py) в корені проєкту, який виконає усі необхідні дії.

1. Зчитується файл конфігурації `config/build_config.yaml`
2. Створюється EXE - [scripts/build_exe.py](scripts/build_exe.py)
3. Формуємо маніфест з [AppxManifest-template.xml](packaging/msix/AppxManifest-template.xml)
   за допомогою [scripts/application_manifest.py](scripts/application_manifest.py),
   результат кладемо в `./build/`
4. Створюємо MSIX за допомогою [scripts/build_msix.py](scripts/build_msix.py),
   який викликає `MakeAppx.exe`, розміщення якого задане в `yaml`
5. Підписуємо пакета за допомогою сертифіката, адреса та ім'я файлу якого задається в `yaml`,
   а пароль від сертифікату має бути записаний в файл `.env`: `CERT_PASSWORD=your_password`
6. Створений пакет буде в теці `./dist/`

## Додаткові матеріали

- [PFX: Цифровий підпис для Microsoft Store](https://medium.com/@asilichenko/pfx-цифровий-підпис-для-microsoft-store-dc97a484af40)
- [Встановлення самопідписаного pfx-сертифікату](https://medium.com/@asilichenko/встановлення-самопідписаного-pfx-сертифікату-30ce8a2f00d0)
- Стаття:
  [Як створити MSIX пакет для власної програми](https://medium.com/@asilichenko/як-створити-msix-пакет-для-власної-програми-f312e63aea61)
- Відео: [Як створити MSIX пакет для власної програми](https://www.youtube.com/watch?v=GGudwNrRSlo)
- [Windows SDK downloads](https://learn.microsoft.com/en-us/windows/apps/windows-sdk/downloads)

## 📜 Ліцензія

[MIT](LICENSE) © Oleksii Silichenko