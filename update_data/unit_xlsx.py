import pandas as pd
import os


def merge_excel_files(input_folder: str, output_file: str):
    """
    Объединяет несколько Excel-файлов из указанной папки в один файл,
    удаляя дублирующиеся строки.

    :param input_folder: Путь к папке с Excel-файлами.
    :param output_file: Путь к выходному объединенному Excel-файлу.
    """
    dataframes = []

    # Проверяем, существует ли папка
    if not os.path.exists(input_folder):
        print(f"Папка не найдена: {input_folder}")
        return

    # Читаем все Excel-файлы в папке
    for filename in os.listdir(input_folder):
        if filename.endswith(".xlsx") or filename.endswith(".xls"):
            file_path = os.path.join(input_folder, filename)
            print(f"Обрабатывается файл: {file_path}")

            try:
                # Чтение Excel-файла
                df = pd.read_excel(file_path)
                dataframes.append(df)
            except Exception as e:
                print(f"Ошибка при чтении файла {file_path}: {e}")

    if dataframes:
        try:
            # Объединяем все DataFrame'ы в один
            combined_df = pd.concat(dataframes, ignore_index=True)

            # Удаляем дубликаты
            combined_df_cleaned = combined_df.drop_duplicates()

            # Подсчет количества строк до и после удаления дубликатов
            initial_rows = len(combined_df)
            final_rows = len(combined_df_cleaned)
            print(f"Количество строк до удаления дубликатов: {initial_rows}")
            print(f"Количество строк после удаления дубликатов: {final_rows}")

            # Сохраняем объединенный DataFrame в новый Excel-файл
            combined_df_cleaned.to_excel(
                output_file, index=False, engine='openpyxl')
            print(f"Объединенный файл сохранен: {output_file}")

        except Exception as e:
            print(f"Ошибка при сохранении файла: {e}")
    else:
        print("Excel-файлы не найдены в указанной папке.")


# Пример использования
if __name__ == "__main__":

    input_folder = r"C:\\Users\\test\\"
    output_file = r"C:\\Users\\test.xlsx"

    merge_excel_files(input_folder, output_file)
