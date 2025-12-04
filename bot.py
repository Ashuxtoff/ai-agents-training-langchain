import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-3.5-turbo")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "Ты полезный ассистент.")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN не найден в переменных окружения")

if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY не найден в переменных окружения")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

llm = ChatOpenAI(
    model=LLM_MODEL,
    openai_api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

user_dialogs = {}


@dp.message(Command("start"))
async def cmd_start(message: Message):
    user_id = message.from_user.id
    user_dialogs[user_id] = []
    await message.answer("Привет! Я бот-ассистент.")


def split_long_message(text, max_length=4096):
    if len(text) <= max_length:
        return [text]
    parts = []
    for i in range(0, len(text), max_length):
        parts.append(text[i:i+max_length])
    return parts


@dp.message()
async def message_handler(message: Message):
    try:
        user_id = message.from_user.id
        
        if user_id not in user_dialogs:
            user_dialogs[user_id] = []
        
        messages = [SystemMessage(content=SYSTEM_PROMPT)]
        messages.extend(user_dialogs[user_id])
        messages.append(HumanMessage(content=message.text))
        
        response = await llm.ainvoke(messages)
        
        user_dialogs[user_id].append(HumanMessage(content=message.text))
        user_dialogs[user_id].append(AIMessage(content=response.content))
        
        response_parts = split_long_message(response.content)
        for part in response_parts:
            await message.answer(part)
    except Exception as e:
        logging.error(f"Ошибка при обработке сообщения: {e}")
        await message.answer("Произошла ошибка при обработке запроса.")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

