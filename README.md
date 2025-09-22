# C + Colab: мгновенный старт (5–10 минут)

## Что это
Готовый минимальный проект под **Cursor (AI‑IDE)** + базовый ноутбук для **Google Colab**.

## Быстрый старт (ПК, Cursor)
1. Открой папку проекта в Cursor: *File → Open Folder*.
2. Установи зависимости (если нужны): `pip install -r requirements.txt`
3. Запусти: `python src/main.py`

## Тесты (опционально)
```
python -m pytest -q
```

## Git + GitHub (3 команды)
```
git init
git add . && git commit -m "init: C+Colab starter"
git branch -M main && git remote add origin <URL_твоего_репозитория> && git push -u origin main
```

## Канбан (GitHub Projects, 60 секунд)
- Repo → **Projects** → **New project** → **Board**
- Колонки: Backlog / To do / In progress (WIP 3) / Review / Done
- Импортируй CSV: **kanban_backlog.csv** (лежит в корне этого архива)

## Структура
```
.
├─ src/main.py                # пример кода
├─ tests/test_main.py         # простой автотест
├─ requirements.txt           # зависимости
├─ .gitignore                 # не отслеживаем мусор
├─ .github/ISSUE_TEMPLATE/    # шаблоны задач/PR
│   ├─ bug_report.md
│   ├─ feature_request.md
│   └─ PULL_REQUEST_TEMPLATE.md
├─ kanban_backlog.csv         # импорт в Канбан
└─ colab/quick_colab_starter.ipynb  # ноутбук-скелет
```

Готово. Можно работать.
