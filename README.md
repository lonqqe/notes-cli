# notes-cli — система управления заметками

Итоговый проект по курсу «Программирование на Python». Консольная утилита хранит заметки в JSON, ищет по ключевым словам, фильтрует по тегам и датам, сортирует записи и выводит статистику.

**Автор:** Константин Васильев · **Группа:** ИТ-3 · **Версия:** 1.0.0  
**Репозиторий:** https://github.com/lonqqe/notes-cli (создать и опубликовать отдельно)

## Возможности
- три режима: `process`, `analyze`, `stats`;
- фабрики-замыкания для тегов, дат и ключевых слов, фабрика конвейера;
- `NoteBook` с `__len__`, `__str__`, `__call__`, `__iter__`;
- альтернативные конструкторы `from_json` и `from_notes_list`;
- декораторы `log_calls`, `count_calls`, `measure_time`;
- логирование в консоль и `data/app.log`;
- pytest, coverage, cProfile и timeit;
- CI GitHub Actions и установка через pip.

## Структура
```text
notes-cli/
├── .github/workflows/tests.yml
├── data/notes.json
├── examples/demo_usage.sh
├── src/notes_cli/
│   ├── analyzers/        # NoteBook
│   ├── decorators/       # декораторы
│   ├── factories/        # фабрики-замыкания
│   ├── pipeline/         # конвейер
│   ├── cli.py
│   └── logger.py
├── tests/
├── main.py
├── REPORT.md
├── pyproject.toml
└── README.md
```

## Установка
Python 3.10+.
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[test]"
```

## Формат данных
Входной файл — JSON-массив словарей. Каждая заметка содержит `title` (строка), `content` (строка), `tags` (список строк), `created_at` (дата `YYYY-MM-DD`). Пример `data/notes.json`:
```json
[
  {"title":"Идеи для проекта","content":"Сделать CLI-утилиту","tags":["работа","python"],"created_at":"2026-10-15"}
]
```

## CLI
| Аргумент | Короткий | Тип | Назначение |
|---|---|---|---|
| `--input` | `-i` | str, обязателен | JSON-файл с заметками |
| `--output` | `-o` | str | путь результата, по умолчанию `data/output.json` |
| `--mode` | `-m` | выбор | `process`, `analyze`, `stats` |
| `--verbose` | `-v` | флаг | подробный уровень DEBUG |
| `--tag` | — | str | фильтр по тегу |
| `--after-date` | — | дата | дата создания не раньше указанной |
| `--keyword` | — | str | поиск в заголовке и содержимом |

## Примеры запуска
```bash
python main.py --help
python main.py -i data/notes.json -o data/output.json --mode process --tag python
python main.py -i data/notes.json --mode analyze --keyword "проект" -v
python main.py -i data/notes.json --mode stats --after-date 2026-11-01
python main.py -i data/notes.json --mode process --after-date 2026-11-01 --tag учёба
```

`process` применяет фильтры, сортирует по дате и сохраняет JSON. `analyze` показывает количество найденных записей, дубликаты заголовков и группировку по тегам. `stats` показывает общее количество заметок, распределение тегов и помесячную статистику.

## Тестирование и покрытие
```bash
python -m pip install -e ".[test]"
coverage run -m pytest tests/ -v
coverage report
coverage html
```
Требование проекта — не менее 12 тестов и покрытие от 70%; целевой показатель по методичке для этого проекта — 15 тестов и 75%.

## Профилирование
```bash
python -m cProfile -s cumulative main.py -i data/notes.json --mode process --tag python
python tools/profile_project.py
```
Профилирование запускается на локальной машине; результаты фиксируются в `REPORT.md`. (Скрипт `tools/profile_project.py` создаётся вместе с отчётом.)

## Коды завершения
| Код | Значение |
|---:|---|
| 0 | успешное выполнение |
| 1 | файл отсутствует / нет доступа на чтение |
| 2 | ошибка аргументов даты или записи |
| 3 | некорректный JSON или структура |

## Логирование
Лог записывается одновременно в консоль и `data/app.log`; файл открывается в режиме дозаписи. Без `-v` консоль показывает INFO и выше, с `-v` — DEBUG и выше.

## Бонусные задания
- GitHub Actions: `.github/workflows/tests.yml` — тесты при push и pull request.
- `pyproject.toml`: установка `pip install -e .`.

## Публикация на GitHub
Создай пустой публичный репозиторий `notes-cli`, затем из папки проекта выполни:
```bash
git init
git add .
git commit -m "chore: initialize notes cli project"
git branch -M main
git remote add origin https://github.com/lonqqe/notes-cli.git
git push -u origin main
```
Для соблюдения методички сделай минимум 6 осмысленных Conventional Commits и две feature-ветки, слитые в main. История не должна имитироваться задним числом.
