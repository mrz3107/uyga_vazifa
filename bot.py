import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart,Command

dp = Dispatcher()

@dp.message(F.text)
async def text_handler(msg: Message):
    await msg.answer("Text qabul qilindi")

@dp.message(F.photo)
async def photo_handler(msg: Message):
    await msg.answer("Rasm qabul qilindi!")

@dp.message(F.audio)
async def audio_handler(msg: Message):
    await msg.answer("Audio qabul qilindi!")

@dp.message(F.voice)
async def voice_handler(msg: Message):
    await msg.answer("Voice qabul qilindi!")

@dp.message(F.video)
async def video_handler(msg: Message):
    await msg.answer("Video qabul qilindi!")

@dp.message()
async def echo(msg:Message):
    await msg.answer(msg.text)

async def main():
    await dp.start_polling(bot)

async def main():
    bot = Bot(token="8529814746:AAFt_KchVIPhYtNV9-CdLDGJ_91Nt4saeA4")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())