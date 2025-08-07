import pandas as pd


def csv_to_excel(input_csv: str, output_excel: str):
    """
    Преобразует CSV-файл в Excel-документ.

    :param input_csv: Путь к входному CSV-файлу.
    :param output_excel: Путь к выходному Excel-файлу.
    """
    try:
        # Чтение CSV-файла
        print(f"Чтение CSV-файла: {input_csv}")
        df = pd.read_csv(input_csv)

        # Экспорт DataFrame в Excel
        print(f"Сохранение данных в Excel: {output_excel}")
        df.to_excel(output_excel, index=False, engine='openpyxl')

        print(f"Файл успешно сохранен в формате Excel: {output_excel}")

    except FileNotFoundError:
        print(f"Ошибка: Файл не найден: {input_csv}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


# Пример использования
if __name__ == "__main__":

    input_csv = r"D:\\Users\\test.csv"
    output_excel = r"D:\\Users\\test1.xlsx"

    csv_to_excel(input_csv, output_excel)
