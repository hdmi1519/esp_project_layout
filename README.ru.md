# 🚀 ESP32 Project Layout
---

## 🛠 1. Настройка окружения

1. Установите Python 3 и Go-Task (утилиту выполнения Taskfile):
   - macOS: `brew install go-task/tap/go-task python`
   - Linux (Ubuntu/Debian): `sudo snap install task --classic` (или через официальный скрипт)
   - Windows: `winget install Task.Task` (или `choco install go-task`)

2. Создайте виртуальное окружение и установите зависимости:
   ```bash
   # macOS / Linux:
   python3 -m venv .venv
   source .venv/bin/activate

   # Windows (PowerShell):
   python -m venv .venv
   .venv\Scripts\Activate.ps1

   # Установка mpremote, заглушек типов и esptool:
   pip install mpremote micropython-esp32-stubs esptool
   ```
---

## ⚡ 2. Прошивка ESP32 (MicroPython)

Если плата чистая или требуется обновить прошивку:

1. Скачайте бинарный файл MicroPython: https://micropython.org/download/esp32/
2. Установите `esptool`:
   `pip install esptool`
3. Очистите Flash-память:
   `esptool.py --chip esp32 --port /dev/tty.usbserial-* erase_flash`
4. Запишите прошивку:
   `esptool.py --chip esp32 --port /dev/tty.usbserial-* --baud 460800 write_flash -z 0x1000 firmware.bin`

---

## 📁 3. Структура проекта
```
└── 📁.vscode
    ├── extensions.json
    ├── settings.json
    ├── tasks.json
└── 📁config
    ├── config.py
└── 📁data
    ├── some-data
└── 📁lib
    ├── bootstrap.py
└── 📁src
    └── 📁app
        ├── app.py
    └── 📁logger
        ├── setup.py
    └── 📁utils
        ├── system_info.py
├── .micropico
├── main.py
└── taskfile.yaml
```
---

## ⚙️ 4. Использование Taskfile (`task`)

Все процессы разработки управляются через `taskfile.yaml`:

- task dev    : [Основная] Загружает файлы проекта на ESP32 и сразу открывает консоль REPL
- task upload : Загружает изменённые или все файлы проекта на ESP32
- task run    : Загружает файлы и выполняет мягкую перезагрузку (mpremote reset)
- task repl   : Открывает интерактивную консоль MicroPython REPL
- task clean  : Удаляет все файлы проекта из файловой системы ESP32
- task ls     : Выводит список всех файлов, находящихся на чипе

---

## 💡 5. Горячие клавиши в REPL (`task repl` / `task dev`)

* Ctrl + C — Остановить выполнение текущего скрипта.
* Ctrl + D — Выполнить мягкую перезагрузку (Soft Reset).
* Ctrl + ] (или Ctrl + X) — Выйти из REPL обратно в терминал macOS.

---

## 📊 6. Логирование и системная диагностика

При старте приложения системные метрики автоматически записываются в лог через `SystemInfo.log()`:
* Частота процессора и температура кристалла.
* Использование оперативной памяти RAM (Занято / Всего / % свободной).
* Статистика файловой системы Flash VFS.

Настройка диагностики в `config/config.py`:
```
LOG_LEVEL = logging.DEBUG
SYSTEM_INFO_LOG = True  # Включить/выключить логи системной информации
```
<p align="center">
  <b>Language / Язык:</b><br>
  <a href="./README.md"><b>English</b></a> | <b>Русский</b>
</p>