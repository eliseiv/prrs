import pandas as pd


def count_ids_in_excel(file_path):
    # Чтение Excel-файла
    df = pd.read_excel(file_path)

    # Проверка, что файл содержит данные
    if df.empty:
        print("Файл пуст.")
        return

    # Извлечение первого столбца (предполагаем, что он содержит ID)
    if df.shape[1] < 1:
        print("В файле нет данных в первом столбце.")
        return

    # Получаем первый столбец
    id_column = df.iloc[:, 0]

    # Создаем словарь для подсчета ID по префиксам
    prefix_count = {}

    for id_value in id_column:
        # Извлекаем префикс до первого дефиса
        if isinstance(id_value, str) and '-' in id_value:
            prefix = id_value.split('-')[0]
            prefix_count[prefix] = prefix_count.get(prefix, 0) + 1
        else:
            print(f"Некорректный формат ID: {id_value}")

    # Выводим результат
    for prefix, count in prefix_count.items():
        print(f"{prefix} - {count} ID")

    # Выводим общее количество строк в файле
    total_rows = len(id_column)
    print(f"\nОбщее количество строк в файле: {total_rows}")


file_path = r"C:\\Users\\test.xlsx"
count_ids_in_excel(file_path)
