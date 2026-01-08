## Требования
- Python 3.10+
- Google Chrome (для локального запуска)

## Установка (локально)
```bash
python -m venv .venv

# Windows:
.\.venv\Scripts\activate

pip install -r requirements.txt

## Запуск (Терминал)
для запуска кода надо написать в терменали (pytest)

## Сборка HTML-отчёта allure
Из корня проекта: bash command: 
allure generate allure-results -o allure-report --clean
создается папка allurre-report

## Открыть отчёт в браузере
bash command: Откроется браузер автоматически
allure open allure-report

## Сборка Docker-образа (build)
Перейди в папку проекта, где лежит Dockerfile:
bash command:
cd "C:\Users\abdal\Desktop\AQA Python"

## Запусти сборку:
bash command:
docker build -t aqa-selenium .

## Запуск контейнера (run)
bash command:
docker run --rm aqa-selenium

Docker создаёт контейнер
запускает pytest
показывает результат в консоли
после завершения контейнер удаляется (--rm)

# allure-results появятся на хосте, и можно открыть отчёт:
bash command:
allure generate allure-results -o allure-report --clean
allure open allure-report