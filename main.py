import os
import logging
from typing import Optional
from seleniumbase import SB
import csv
from proxy import proxys

class SBDriver:
    @staticmethod
    def generate_id_sequences():
        # Создаем списки для каждого префикса
        sequence_1 = [
            f"DENMSP-{str(i).zfill(6)}" for i in range(28000, 28500)]
        sequence_2 = [
            f"LAZMSP-{str(i).zfill(6)}" for i in range(15263, 15500)]
        sequence_3 = [
            f"LAZABQ-{str(i).zfill(6)}" for i in range(5263, 5500)]
        sequence_4 = [
            f"LAZELP-{str(i).zfill(6)}" for i in range(5263, 5500)]

        # Объединяем последовательности, чередуя ключи
        combined_sequence = []
        sequences = [sequence_1]
        max_length = max(len(seq) for seq in sequences)

        for i in range(max_length):
            for seq in sequences:
                if i < len(seq):
                    combined_sequence.append(seq[i])

        return combined_sequence

    @staticmethod
    def fetch_content(url: str):
        content = ''
        proxy_index = 0
        total_proxies = len(proxys)
        try:
            # Проверяем, существует ли файл
            file_exists = os.path.isfile('combined_data2.csv')

            # Открываем файл в режиме 'a' (append)
            with open('combined_data2.csv', mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)

                # Записываем заголовок только если файл не существует
                if not file_exists:
                    writer.writerow([
                        "ID", "Address", "Plate Number", "Country", "State", "Notice Reason",
                        "Entry Date", "Exit Date", "Notice Created",
                        'Ticket payment date', 'Ticket expire date'
                    ])

                # Генерируем последовательность ID
                id_sequences = SBDriver.generate_id_sequences()

                for current_id in id_sequences:
                    proxy_domen = proxys[proxy_index]
                    proxy_index = (proxy_index + 1) % total_proxies
                    try:
                        with SB(
                                uc=True,
                                browser='chrome',
                                proxy=f'socks5://{proxy_domen}'
                        ) as sb:
                            sb.open(url)
                            sb.sleep(5)
                            notice_button_xpath = '/html/body/app-root/div[2]/app-fine-payment/div/div/div[2]/div/div/button[1]'

                            sb.click(notice_button_xpath)
                            input_xpath = '/html/body/app-root/div[2]/app-fine-payment/div/div/div[2]/div/form/div/input'

                            sb.type(input_xpath, current_id)
                            search_button_xpath = '/html/body/app-root/div[2]/app-fine-payment/div/div/div[2]/div/form/button'
                            sb.click(search_button_xpath)
                            sb.sleep(9)

                            data = {
                                "ID": current_id,
                                "Address": sb.get_text(f"//h5[text()='{current_id}']/ancestor::div[contains(@class, 'collapse-item')]//div[@aria-hidden='false']/preceding-sibling::div[1]//div[contains(text(), ',')]"),
                                "Plate Number": sb.get_text(f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' Plate number ']/following-sibling::div[1]"),
                                "Country": sb.get_text(f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' Country ']/following-sibling::div[1]"),
                                "State": sb.get_text(f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' State ']/following-sibling::div[1]"),
                                "Notice Reason": sb.get_text(f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' Notice reason ']/following-sibling::div[1]"),
                                "Entry Date": sb.get_text(f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' Entry date ']/following-sibling::div[1]"),
                                "Exit Date": sb.get_text(f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' Exit date ']/following-sibling::div[1]"),
                                "Notice Created": sb.get_text(f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' Notice created ']/following-sibling::div[1]"),
                                "Ticket payment date": "-",
                                "Ticket expire date": "-"
                            }

                            # Проверка наличия дополнительных полей
                            ticket_payment_date_xpath = f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' Ticket payment date ']/following-sibling::div[1]"
                            if sb.is_element_present(ticket_payment_date_xpath):
                                data["Ticket payment date"] = sb.get_text(
                                    ticket_payment_date_xpath)
                            ticket_expire_date_xpath = f"//h5[text()='{current_id}']/following::div[contains(@class, 'notice-details-container')]//div[text()=' Ticket expire date ']/following-sibling::div[1]"
                            if sb.is_element_present(ticket_expire_date_xpath):
                                data["Ticket expire date"] = sb.get_text(
                                    ticket_expire_date_xpath)

                            # Запись данных в CSV
                            writer.writerow([
                                data["ID"], data["Address"], data["Plate Number"], data["Country"], data["State"],
                                data["Notice Reason"], data["Entry Date"], data["Exit Date"], data["Notice Created"],
                                data["Ticket payment date"], data["Ticket expire date"]
                            ])
                            file.flush()
                            logging.info(
                                f"Data for {current_id} successfully collected.")
                            print(
                                f"Data for {current_id} successfully collected.")
                            sb.sleep(1)
                    except Exception as err:
                        print(f"Data for {current_id} was not found")
                        sb.sleep(1)
        except Exception as err:
            logging.error(f"Error occurred: {err}")


if __name__ == "__main__":
    try:
        url = 'https://arc.asuratechnologies.com/Payment/Elavon'
        SBDriver.fetch_content(url)
    except KeyboardInterrupt:
        pass
