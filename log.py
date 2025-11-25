import argparse
import json
from datetime import datetime, timedelta


DATA_FILE = 'entries.json'


parser = argparse.ArgumentParser(
    description='🤔 Daily Log - твой личный дневник'
)

subparser = parser.add_subparsers(dest='command', help='Команды')

add_parser = subparser.add_parser('add', help='Создать новую запись')
add_parser.add_argument('text', help='Текст записи')
add_parser.add_argument('--tag', '--t', default='general', help='Укажите тэг')
add_parser.add_argument(
    '--time', '--T',
    type=int,
    help='Потраченное время (мин)'
)

report_parcer = subparser.add_parser('report', help='Показать отчёт за период')
report_parcer.add_argument(
    'period',
    choices=['week', 'today'],
    help='Выберите период (неделя/день)'
)


def load_entries():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_entries(entries):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)


args = parser.parse_args()

if args.command == 'add':
    entry = {
        'date': datetime.now().strftime('%d.%m.%Y'),
        'time': datetime.now().strftime('%H:%M:%S'),
        'text': args.text,
        'tag': args.tag,
        'duration': args.time
    }
    entries = load_entries()
    entries.append(entry)
    save_entries(entries)
    print('Запись успешно добавлена')
elif args.command == "report":
    entries = load_entries()
    today = datetime.now().date()
    week_ago = today - timedelta(days=7)

    def is_today(date_str):
        return datetime.strptime(date_str, '%d.%m.%Y').date() == today

    def is_this_week(date_str):
        entry_date = datetime.strptime(date_str, '%d.%m.%Y').date()
        return week_ago <= entry_date <= today
    if args.period == 'today':
        filtered = [e for e in entries if is_today(e['date'])]
        title = f"📆 Отчёт за сегодня ({today.strftime('%d.%m.%Y')})"
    else:
        filtered = [e for e in entries if is_this_week(e['date'])]
        title = (
            f"📆 Отчёт за неделю ({week_ago.strftime('%d.%m.%Y')} "
            f"- {today.strftime('%d.%m.%Y')})"
        )
    if not filtered:
        print('Нет записей.')
        pass
    total_time = sum(e['duration'] for e in filtered if e['duration'])
    tag_count: dict[str, int] = {}
    for e in filtered:
        tag = e['tag']
        tag_count[tag] = tag_count.get(tag, 0) + 1

    print(title)
    print('-' * 50)
    print(f'✅ Количество записей: {len(filtered)}')
    print(f'⏳ Суммарно: {total_time} мин')
    print(
        f"🎯 Теги: {', '.join(f'{t} ({c})' for t, c in tag_count.items())}"
    )
    for i, e in enumerate(filtered, 1):
        duration = f" ({e['duration']} мин)" if e['duration'] else ""
        print(f"{i}. [{e['tag']}] {e['text']}{duration}")
