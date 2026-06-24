# Скрипт для измерения скорости скачивания данных по HTTP(S).
## Тестовое задание для "Это Легко"
### Автор Марина Андреева

## Описание

Скрипт выполняет 10 последовательных запросов к указанному URL, вычисляет:
* среднее время выполнения запроса;
* средний объём скачанных данных;
* среднюю скорость скачивания в МБ/с.

## Инструкция по развертыванию проекта

### Клонировать репозиторий

```bash
git clone https://github.com/marich1983/TestSpeed
cd TestSpeed
```

### Создать виртуальное окружение

```bash
python -m venv venv
```

### Активировать виртуальное окружение

#### Linux / macOS

```bash
source venv/bin/activate
```

#### Windows

```bash
venv\Scripts\activate
```

### Установить зависимости

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python main.py https://optim.tildacdn.com/tild3933-3132-4365-b134-386361356662/-/format/webp/exportImg.JPG.webp
```

## Пример результата

```text
{'avg_time': 0.6335, 'avg_size': 0.4964, 'speed': 0.7836}
```


