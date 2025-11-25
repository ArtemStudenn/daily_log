# Daily Log

Инструмент для учёта выполненных за день задач и потраченного на них времени (в минутах).

Позволяет логировать свои задачи, а также просматривать отчёты за сегодня/прошедшую неделю.

Задачи сохраняются в файле **entries.json**.

---

## Запуск проекта

```
git clone https://github.com/ArtemStudenn/daily-log

cd daily-log/

python -m venv venv

source venv/Scripts/activate  # Windows
source venv/bin/activate  # MacOS/Linux
```

---

## Примеры запросов для работы

### Добавление записи

```
python log.py add <'Сделал важные дела'> --tag <important> --time <60>
```

### Просмотр отчёта

```
python log.py report today/week
```

### Справки

**Общая**

```
python log.py -h
```

**По командам**

```
python log.py add/command -h
```

---

## Автор

[Студенников Артем](https://github.com/ArtemStudenn)
