import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# Получаем текст из переменных окружения
raw_admin_id = os.getenv("ADMIN_ID")

# Превращаем в число только если текст не пустой
if raw_admin_id:
    ADMIN_ID = int(raw_admin_id)
else:
    ADMIN_ID = None