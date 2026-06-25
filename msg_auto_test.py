import os
import time
import random

import pandas as pd
import requests
from dotenv import load_dotenv


load_dotenv()


def send_msg(phone_number, text):
    base_url = os.getenv('GREEN_API_BASE_URL')
    instance = os.getenv('GREEN_API_INSTANCE')
    token = os.getenv('GREEN_API_TOKEN')
    url = f'{base_url}/{instance}/sendMessage/{token}'

    payload = {
        'chatId': f'{phone_number}@c.us',
        'message': text
    }
    headers = {
        'Content-Type': 'application/json'
    }
    requests.post(url, json=payload, headers=headers)


def msg_generate(file_path):
    cols = 'A,B,C,D,E,F,G'
    df = pd.read_excel(file_path, usecols=cols, dtype={0: str, 1: str, 2: str,
                                                       3: str, 4: str, 5: str,
                                                       6: str})

    for _, row in df.iterrows():
        key = str(row.iloc[0]).strip()
        holder = row.iloc[1]
        plan = row.iloc[3]
        meeting = row.iloc[4]
        study = row.iloc[5]
        phone_number = row.iloc[6]

        to_num = pd.to_numeric(plan, errors='coerce')
        is_plan_done = bool(
            str(plan).strip().lower() == 'план выполнен'
            or (pd.notna(to_num) and to_num <= 0)
        )
        plan_text = (
            f'{to_num:,.2f}'.replace(',', ' ') if pd.notna(to_num)
            else str(plan)
        )

        is_meeting_done = bool(str(meeting).strip().lower() == 'выполнил')

        to_num_study = pd.to_numeric(study, errors='coerce')
        is_study_done = bool(
            str(study).strip().lower() == 'выполнил'
            or (to_num_study and to_num_study <= 0)
        )
        lessons_count = (
            f'{to_num_study}' if pd.notna(to_num_study)
            else str(study)
        )

        match (is_plan_done, is_meeting_done, is_study_done):
            case (True, True, True):
                continue

            case (False, True, True):
                msg = (
                    f'Уважаемая {holder}, по ПВ {key} оповещаем Вас о том, что'
                    f' для получения удвоенных выплат за май необходимо '
                    f'довыполнить {plan_text} по основному плану. План по '
                    f'встречам и обучение в \"Школе здоровья\" Вами выполнены.'
                )
                send_msg(phone_number, msg)
                time.sleep(random.randint(5, 10))

            case (True, False, True):
                msg = (
                    f'Уважаемая {holder}, по ПВ {key} оповещаем Вас о том, что'
                    f' для получения удвоенных выплат за май необходимо еще '
                    f'провести мероприятия. Основной план и обучение в '
                    f'\"Школе здоровья\" Вами выполнены.'
                )
                send_msg(phone_number, msg)
                time.sleep(random.randint(5, 10))

            case (True, True, False):
                msg = (
                    f'Уважаемая {holder}, по ПВ {key} оповещаем Вас о том, что '
                    f'для получения удвоенных выплат за май основной план и '
                    f'встречи Вами выполнены. В \"Школе здоровья\" (Драйв) '
                    f'Вам осталось пройти еще {lessons_count} уроков.'
                )
                send_msg(phone_number, msg)
                time.sleep(random.randint(5, 10))

            case (False, False, True):
                msg = (
                    f'Уважаемая {holder}, по ПВ {key} оповещаем Вас о том, что '
                    f'для получения удвоенных выплат за май необходимо '
                    f'довыполнить {plan_text} по основному плану и провести '
                    f'мероприятия. Обучение в \"Школе здоровья\" Вами выполнено.'
                )
                send_msg(phone_number, msg)
                time.sleep(random.randint(5, 10))

            case (False, True, False):
                msg = (
                    f'Уважаемая {holder}, по ПВ {key} оповещаем Вас о том, что '
                    f'для получения удвоенных выплат за май необходимо '
                    f'довыполнить {plan_text} по основному плану. План по '
                    f'встречам Вами выполнен, но в \"Школе здоровья\" (Драйв) '
                    f'Вам осталось пройти еще {lessons_count} уроков.'
                )
                send_msg(phone_number, msg)
                time.sleep(random.randint(5, 10))

            case (True, False, False):
                msg = (
                    f'Уважаемая {holder}, по ПВ {key} оповещаем Вас о том, что '
                    f'для получения удвоенных выплат за май основной план '
                    f'Вами выполнен. Однако Вам необходимо провести '
                    f'мероприятия и пройти еще {lessons_count} уроков в '
                    f'\"Школе здоровья\" (Драйв).'
                )
                send_msg(phone_number, msg)
                time.sleep(random.randint(5, 10))

            case (False, False, False):
                msg = (
                    f'Уважаемая {holder}, по ПВ {key} оповещаем Вас о том, что '
                    f'для получения удвоенных выплат за май необходимо '
                    f'довыполнить {plan_text} по основному плану, провести '
                    f'мероприятия и пройти еще {lessons_count} уроков в '
                    f'\"Школе здоровья\" (Драйв).'
                )
                send_msg(phone_number, msg)
                time.sleep(random.randint(5, 10))

            case _:
                print(f'!!! ОШИБКА: Проверьте данные держателя {holder}')


if __name__ == '__main__':
    msg_generate('main_tabe.xlsx')
