import pandas as pd


def remove_duplicates(input_file: str, output_file: str):
    """
    Удаляет дублирующие строки из CSV-файла и сохраняет результат в новый файл.

    :param input_file: Путь к входному CSV-файлу.
    :param output_file: Путь к выходному CSV-файлу без дубликатов.
    """
    try:
        # Чтение CSV-файла
        print(f"Чтение файла: {input_file}")
        df = pd.read_csv(input_file)

        # Подсчет количества строк до удаления дубликатов
        initial_rows = len(df)
        print(f"Количество строк до удаления дубликатов: {initial_rows}")

        # Удаление дубликатов
        df_cleaned = df.drop_duplicates()

        # Подсчет количества строк после удаления дубликатов
        final_rows = len(df_cleaned)
        print(f"Количество строк после удаления дубликатов: {final_rows}")

        # Сохранение очищенного DataFrame в новый CSV-файл
        df_cleaned.to_csv(output_file, index=False, encoding='utf-8')
        print(f"Файл без дубликатов сохранен: {output_file}")

    except FileNotFoundError:
        print(f"Ошибка: Файл не найден: {input_file}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


# Пример использования
if __name__ == "__main__":

    input_file = r"C:\\Users\\test.csv"
    output_file = r"C:\\Users\\test1.csv"

    remove_duplicates(input_file, output_file)
