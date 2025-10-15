# 🚀 Инструкция по развертыванию

## Локальное развертывание

### 1. Подготовка окружения

```bash
# Клонирование репозитория
git clone https://github.com/yourusername/financial-bot.git
cd financial-bot

# Создание виртуального окружения
python -m venv venv

# Активация виртуального окружения
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt
```

### 2. Настройка конфигурации

```bash
# Копирование примера конфигурации
cp config.example.py config.py

# Редактирование конфигурации
# Замените YOUR_BOT_TOKEN_HERE на ваш токен бота
# Замените YOUR_API_KEY_HERE на ваш API ключ
```

### 3. Запуск бота

```bash
python main.py
```

## Развертывание на сервере

### Использование systemd (Linux)

1. Создайте файл сервиса `/etc/systemd/system/financial-bot.service`:

```ini
[Unit]
Description=Financial Bot
After=network.target

[Service]
Type=simple
User=yourusername
WorkingDirectory=/path/to/financial-bot
Environment=PATH=/path/to/financial-bot/venv/bin
ExecStart=/path/to/financial-bot/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

2. Запустите сервис:

```bash
sudo systemctl daemon-reload
sudo systemctl enable financial-bot
sudo systemctl start financial-bot
```

### Использование Docker

1. Создайте `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "main.py"]
```

2. Создайте `docker-compose.yml`:

```yaml
version: '3.8'

services:
  financial-bot:
    build: .
    restart: unless-stopped
    volumes:
      - ./user.db:/app/user.db
    environment:
      - TOKEN=your_bot_token
      - EXCHANGERATE_API_KEY=your_api_key
```

3. Запустите:

```bash
docker-compose up -d
```

## Мониторинг

### Просмотр логов

```bash
# Локально
python main.py

# Systemd
sudo journalctl -u financial-bot -f

# Docker
docker-compose logs -f
```

### Проверка состояния

```bash
# Systemd
sudo systemctl status financial-bot

# Docker
docker-compose ps
```

## Резервное копирование

### База данных

```bash
# Создание резервной копии
cp user.db backup_$(date +%Y%m%d_%H%M%S).db

# Восстановление
cp backup_20250115_143022.db user.db
```

### Автоматическое резервное копирование

Создайте скрипт `backup.sh`:

```bash
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
cp user.db "backups/backup_$DATE.db"
find backups/ -name "backup_*.db" -mtime +7 -delete
```

Добавьте в crontab:

```bash
# Ежедневное резервное копирование в 2:00
0 2 * * * /path/to/backup.sh
```

## Безопасность

### 1. Переменные окружения

Создайте `.env` файл:

```env
TOKEN=your_bot_token_here
EXCHANGERATE_API_KEY=your_api_key_here
```

Обновите `config.py`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN')
EXCHANGERATE_API_KEY = os.getenv('EXCHANGERATE_API_KEY')
```

### 2. Права доступа

```bash
# Установка правильных прав
chmod 600 config.py
chmod 644 user.db
```

### 3. Firewall

```bash
# Разрешить только исходящие соединения
sudo ufw allow out 443
sudo ufw allow out 80
```

## Масштабирование

### Горизонтальное масштабирование

1. Используйте Redis для хранения состояний FSM
2. Настройте балансировщик нагрузки
3. Используйте PostgreSQL вместо SQLite

### Вертикальное масштабирование

1. Увеличьте ресурсы сервера
2. Оптимизируйте код
3. Используйте кэширование

## Troubleshooting

### Частые проблемы

1. **Бот не отвечает**
   - Проверьте токен
   - Проверьте интернет-соединение
   - Проверьте логи

2. **Ошибки API**
   - Проверьте API ключ
   - Проверьте лимиты API
   - Добавьте обработку ошибок

3. **Проблемы с базой данных**
   - Проверьте права доступа
   - Проверьте свободное место
   - Создайте резервную копию

### Логирование

Добавьте в `main.py`:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)
```
