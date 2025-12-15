import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message

from openai import OpenAI

import os
from dotenv import load_dotenv

load_dotenv()
API = os.getenv("API")
CHAT= os.getenv("CHAT")

client = OpenAI(
  base_url="https://api.langdock.com/openai/eu/v1",
  api_key=CHAT
)

dp = Dispatcher()
@dp.message(Command('start'))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom, {html.bold(message.from_user.full_name)}!")

async  def Chat(h:str):
    completion = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "user", "content": h}
        ]
    )
    return completion.choices[0].message.content

@dp.message()
async def echo_handler(message: Message) -> None:
    global h
    try:
        h= await message.answer("🔎")
        await message.answer(f"{await Chat(message.text)}")
        await h.delete()
    except:
        await h.delete()
        await message.answer("Bunday habar yo`q")

async def main() -> None:
    bot = Bot(token=API, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
