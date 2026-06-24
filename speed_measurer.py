# Написать скрипт-замерятель скорости интернета со своего компьютера.
# Он должен принимать адрес, куда стучаться (какая-нибудь тяжелая картинка) ,
# запускать последовательно 10 запросов к этому адресу, дожидаться ответа,
# вычислять среднее время запроса, объем скачанных данных и печатать в консоли
# скорость мб/с.

# Ответ залить на github и дать репозиторий с инструкциями.

# https://optim.tildacdn.com/tild3933-3132-4365-b134-386361356662/-/format/webp/exportImg.JPG.webp


import requests
import time

def measurer(url: str) -> dict:
    try:
        total_time = 0
        total_size = 0

        for _ in range(10):
            start = time.time()
            res = requests.get(url)

            if res.status_code != 200:
                raise RuntimeError(f"Unexpected status code: {res.status_code}")

            finish = time.time()

            total_size += len(res.content)
            total_time += finish - start

        avg_time = total_time / 10
        avg_size = total_size / 1024 / 1024 / 10

        return {
            'avg_time': round(avg_time, 4),
            'avg_size': round(avg_size, 4),
            'speed': round(avg_size / avg_time, 4)
                }

    except Exception as e:
        print('Something wrong', e)

if __name__ == '__main__':
    url = input('Input url to measure here: ').strip()

    # URL checking script should be here

    print(measurer(url))


