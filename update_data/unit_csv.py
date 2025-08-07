import pandas as pd
import os


def merge_csv_files(input_folder: str, output_file: str):
    """
    Объединяет все CSV-файлы из указанной папки в один файл.

    :param input_folder: Путь к папке с CSV-файлами.
    :param output_file: Путь к выходному объединенному CSV-файлу.
    """
    # Список для хранения DataFrame'ов
    dataframes = []

    # Проходим по всем файлам в папке
    for filename in os.listdir(input_folder):
        if filename.endswith(".csv"):  # Проверяем, что файл имеет расширение .csv
            file_path = os.path.join(input_folder, filename)
            print(f"Обрабатывается файл: {file_path}")

            # Читаем CSV-файл в DataFrame
            df = pd.read_csv(file_path)

            # Добавляем DataFrame в список
            dataframes.append(df)

    # Объединяем все DataFrame'ы в один
    if dataframes:
        combined_df = pd.concat(dataframes, ignore_index=True)

        # Сохраняем объединенный DataFrame в новый CSV-файл
        combined_df.to_csv(output_file, index=False, encoding='utf-8')
        print(f"Объединенный файл сохранен: {output_file}")
    else:
        print("CSV-файлы не найдены в указанной папке.")


# Пример использования
if __name__ == "__main__":

    input_folder = r"C:\\Users\\test\\"
    output_file = r"C:\\Users\\test.csv"

    merge_csv_files(input_folder, output_file)
