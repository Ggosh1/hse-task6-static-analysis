# Домашнее задание 6. Статический анализ и CI

Клиент банковских операций на Python и Java-сервер для системных тестов.

## Запуск

Понадобятся Python 3.12 и JDK 17 или новее. GitHub Actions использует JDK 21.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-analysis.txt
python scripts/static_analysis.py
```

Скрипт запускает Black, Flake8, Flake8 Cognitive Complexity, Pyrefly, Vulture,
Bandit и pytest. При неуспешной проверке он записывает её вывод и код завершения в
`static-analysis.md` и возвращает этот код. Системные тесты запускают приложенный
Java-сервер на динамически выделяемом локальном порту.

## Отчёт

- [Аналитическая часть](reports/analysis.md)
- [Прогоны до исправлений](reports/before.md)
- [Локальный прогон после исправлений](reports/after.md)

В GitHub Actions фактический отчёт доступен в Summary и в artifact
`static-analysis` соответствующего запуска.
