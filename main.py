import csv
import json
import sys


def get_file_format(filename):
    """Определяет формат файла по расширению."""
    if filename.lower().endswith('.csv'):
        return 'csv'
    elif filename.lower().endswith('.json'):
        return 'json'
    else:
        return 'Wrong format'


def csv_to_json(csv_filename, json_filename):
    """Читает CSV (первая строка — заголовки) и сохраняет как JSON-список словарей."""
    rows = []
    with open(csv_filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=',', quotechar='"')
        for row in reader:
            rows.append(row)

    with open(json_filename, 'w', encoding='utf-8') as jsonfile:
        json.dump(rows, jsonfile, ensure_ascii=False, indent=4)

    return rows


def json_to_csv(json_filename, csv_filename):
    """Читает JSON (список словарей) и сохраняет как CSV."""
    with open(json_filename, encoding='utf-8') as jsonfile:
        data = json.load(jsonfile)

    if isinstance(data, dict):
        data = [data]

    if not data:
        raise ValueError('JSON-файл пустой')

    # Собираем все ключи из всех словарей, сохраняя порядок появления
    fieldnames = []
    for item in data:
        for key in item:
            if key not in fieldnames:
                fieldnames.append(key)

    with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    return data


def convert(filename):
    """Конвертирует CSV -> JSON или JSON -> CSV в зависимости от расширения."""
    file_format = get_file_format(filename)

    if file_format == 'csv':
        output = filename[:-4] + '.json'
        rows = csv_to_json(filename, output)
        print(f'{filename} -> {output} ({len(rows)} строк)')
    elif file_format == 'json':
        output = filename[:-5] + '.csv'
        rows = json_to_csv(filename, output)
        print(f'{filename} -> {output} ({len(rows)} строк)')
    else:
        print(f'{filename}: неподдерживаемый формат (нужен .csv или .json)')


if __name__ == '__main__':
    if len(sys.argv) > 1:
        name = sys.argv[1]
    else:
        name = input('Введите имя файла (.csv или .json): ').strip()

    try:
        convert(name)
    except FileNotFoundError:
        print(f'Файл {name} не найден')