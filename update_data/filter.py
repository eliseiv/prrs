import pandas as pd


def sort_excel_by_id(input_file: str, output_file: str):
    """
    Сортирует строки в Excel-файле по значениям в первом столбце (ID).

    :param input_file: Путь к входному Excel-файлу.
    :param output_file: Путь к выходному отсортированному Excel-файлу.
    """
    try:
        # Чтение Excel-файла
        print(f"Чтение файла: {input_file}")
        df = pd.read_excel(input_file)

        # Проверяем, что файл содержит данные
        if df.empty:
            print("Файл пуст.")
            return

        # Определяем название первого столбца
        first_column = df.columns[0]

        # Сортировка данных по первому столбцу (ID)
        print(f"Сортировка данных по столбцу: {first_column}")
        df_sorted = df.sort_values(by=first_column)

        # Сохранение отсортированного DataFrame в новый Excel-файл
        print(f"Сохранение отсортированных данных в файл: {output_file}")
        df_sorted.to_excel(output_file, index=False, engine='openpyxl')

        print(f"Файл успешно отсортирован и сохранен: {output_file}")

    except FileNotFoundError:
        print(f"Ошибка: Файл не найден: {input_file}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


# Пример использования
if __name__ == "__main__":

    input_file = r"C:\\Users\\test.xlsx"
    output_file = r"C:\\Users\\test1.xlsx"

    sort_excel_by_id(input_file, output_file)
