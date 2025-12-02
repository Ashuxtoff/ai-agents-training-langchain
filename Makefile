.PHONY: install run test clean

# Установка зависимостей
install:
	pip install -r requirements.txt

# Запуск бота (пример, нужно будет обновить после создания бота)
run:
	python bot.py

# Тестирование (пример, нужно будет обновить после создания тестов)
test:
	python -m pytest

# Очистка временных файлов
clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

