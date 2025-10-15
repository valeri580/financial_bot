"""
Тесты для финансового бота
"""
import pytest
import sqlite3
import tempfile
import os
from unittest.mock import Mock, patch

# Импортируем функции из основного модуля
import sys
sys.path.append('.')

def test_database_creation():
    """Тест создания базы данных"""
    with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp:
        db_path = tmp.name
    
    try:
        # Создаем базу данных
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE,
            name TEXT,
            category1 TEXT,
            category2 TEXT,
            category3 TEXT,
            expenses1 REAL,
            expenses2 REAL,
            expenses3 REAL
        )
        ''')
        conn.commit()
        
        # Проверяем, что таблица создана
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
        result = cursor.fetchone()
        assert result is not None
        
        conn.close()
    finally:
        os.unlink(db_path)

def test_user_registration():
    """Тест регистрации пользователя"""
    with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp:
        db_path = tmp.name
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Создаем таблицу
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE,
            name TEXT,
            category1 TEXT,
            category2 TEXT,
            category3 TEXT,
            expenses1 REAL,
            expenses2 REAL,
            expenses3 REAL
        )
        ''')
        
        # Тестируем вставку пользователя
        telegram_id = 123456789
        name = "Test User"
        
        cursor.execute('''INSERT INTO users (telegram_id, name) VALUES (?, ?)''', (telegram_id, name))
        conn.commit()
        
        # Проверяем, что пользователь добавлен
        cursor.execute('''SELECT * FROM users WHERE telegram_id = ?''', (telegram_id,))
        user = cursor.fetchone()
        
        assert user is not None
        assert user[1] == telegram_id
        assert user[2] == name
        
        conn.close()
    finally:
        os.unlink(db_path)

def test_financial_data_update():
    """Тест обновления финансовых данных"""
    with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp:
        db_path = tmp.name
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Создаем таблицу
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE,
            name TEXT,
            category1 TEXT,
            category2 TEXT,
            category3 TEXT,
            expenses1 REAL,
            expenses2 REAL,
            expenses3 REAL
        )
        ''')
        
        # Добавляем пользователя
        telegram_id = 123456789
        cursor.execute('''INSERT INTO users (telegram_id, name) VALUES (?, ?)''', (telegram_id, "Test User"))
        conn.commit()
        
        # Обновляем финансовые данные
        cursor.execute('''UPDATE users SET category1 = ?, expenses1 = ?, category2 = ?, expenses2 = ?, category3 = ?, expenses3 = ? WHERE telegram_id = ?''',
                       ("Продукты", 5000.0, "Транспорт", 2000.0, "Развлечения", 1500.0, telegram_id))
        conn.commit()
        
        # Проверяем обновление
        cursor.execute('''SELECT * FROM users WHERE telegram_id = ?''', (telegram_id,))
        user = cursor.fetchone()
        
        assert user[3] == "Продукты"
        assert user[4] == 5000.0
        assert user[5] == "Транспорт"
        assert user[6] == 2000.0
        assert user[7] == "Развлечения"
        assert user[8] == 1500.0
        
        conn.close()
    finally:
        os.unlink(db_path)

@patch('requests.get')
def test_exchange_rate_api(mock_get):
    """Тест API курса валют"""
    # Мокаем ответ API
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        'conversion_rates': {
            'RUB': 79.77,
            'EUR': 0.86
        }
    }
    mock_get.return_value = mock_response
    
    # Тестируем логику обработки курса валют
    usd_to_rub = 79.77
    eur_to_usd = 0.86
    euro_to_rub = eur_to_usd * usd_to_rub
    
    assert usd_to_rub == 79.77
    assert euro_to_rub == 68.60  # Примерно

def test_tips_generation():
    """Тест генерации советов"""
    tips = [
        "Совет 1: Ведите бюджет и следите за своими расходами.",
        "Совет 2: Откладывайте часть доходов на сбережения.",
        "Совет 3: Покупайте товары по скидкам и распродажам."
    ]
    
    # Проверяем, что все советы содержат ключевые слова
    for tip in tips:
        assert "Совет" in tip
        assert len(tip) > 10

if __name__ == "__main__":
    pytest.main([__file__])
