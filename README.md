# reallysmartHOME

Локальная система умного дома. Веб-интерфейс работает с FastAPI, решатель
передаёт команды через IoT-шлюз, а Godot или консольный эмулятор возвращает
состояние устройств. Помощник читает показания, исполняет явные команды
и ищет справку по руководствам.

## Запуск в Windows

Из корня проекта в PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/demo.txt
.\start-demo.ps1 -OpenBrowser
```

Сайт открывается на `http://127.0.0.1:8000`, диагностическая панель шлюза
на `http://127.0.0.1:9000/ui`. Для новой локальной базы имя администратора
и пароль по умолчанию — `admin`. Их можно задать переменными
`ADMIN_NAME` и `ADMIN_PASSWORD` до первого запуска. Для выхода нажмите
`Ctrl+C` в терминале запуска.

По умолчанию используется консольный эмулятор. Для графической сцены
Godot 4 выполните `.\start-demo.ps1 -WithGodot -OpenBrowser`.
Если исполняемый файл движка находится вне PATH, передайте
`-GodotPath 'C:\путь\к\Godot.exe'`.

Из другого окружения можно запустить `python demo.py` из корня проекта.
Параметр `--godot PATH` включает графическую сцену, `--video` открывает сайт.

## Chroma и локальная LLM

Для полного режима установите Ollama и скачайте нужную модель. Затем
установите зависимости и подготовьте первый индекс из каталога `backend`:

```powershell
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe -m pip install -r requirements/rag.txt
Push-Location backend
try {
    $env:RAG_DOWNLOAD = '1'
    ..\.venv\Scripts\python.exe -m app.rag.indexer
} finally {
    Remove-Item Env:RAG_DOWNLOAD -ErrorAction SilentlyContinue
    Pop-Location
}
.\start-full.ps1
```

Флаг `-Console` запускает полный режим с консольным эмулятором,
`-NoBrowser` отключает автоматическое открытие сайта, `-Model` выбирает
имя модели Ollama. Значения из `.env.example` служат образцом переменных
окружения. Скрипты запуска читают настройки из окружения процесса.

## Где искать код

| Путь | Назначение |
| --- | --- |
| `backend/app/main.py`, `bootstrap.py` | Точка входа `app.main:app` и сборка компонентов |
| `backend/app/api/` | HTTP API, каталог и приём событий шлюза |
| `backend/app/auth.py`, `core/` | Учётные записи, сеансы, общие типы, настройки и события |
| `backend/app/solver/` | Исполнение команд, обработка событий, автоматизация, журнал |
| `backend/app/home/` | Адаптеры модели дома для шлюза и локальной заглушки |
| `backend/app/chat/`, `rag/` | Диалог, разбор запросов, поиск по руководствам и генерация |
| `backend/app/storage/` | Хранилища и миграции SQLite |
| `backend/data/` | Начальная конфигурация дома и исходные Markdown-руководства |
| `frontend/` | Статический веб-интерфейс, который FastAPI отдаёт напрямую |
| `iot_gateway/`, `godot_sim/` | Шлюз и графическая симуляция |
| `backend/tests/`, `iot_gateway/tests/`, `tests/integration/` | Проверки компонентов и всей системы |
| `runtime/` | Локальная база `home.sqlite3` и версии индекса `rag/` |

Детали компонентов описаны в [документации решателя](backend/README-solver.md)
и [документации шлюза](iot_gateway/README.md).

## Проверки

Из корня проекта в PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/check.txt
.\.venv\Scripts\python.exe -m playwright install chromium
Push-Location backend
..\.venv\Scripts\python.exe -m pytest -q
Pop-Location
Push-Location iot_gateway
..\.venv\Scripts\python.exe -m pytest -q
Pop-Location
.\.venv\Scripts\python.exe -m pytest -q tests/integration
```
