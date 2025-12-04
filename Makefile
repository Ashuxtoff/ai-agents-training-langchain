.PHONY: install run test clean

# Установка зависимостей
install:
	venv/bin/pip install -r requirements.txt

# Запуск бота
run:
	venv/bin/python bot.py

# Тестирование (пример, нужно будет обновить после создания тестов)
test:
	venv/bin/python -m pytest

# Очистка временных файлов
clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

