from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart,Command
from aiogram.types import Message
import asyncio

dp=Dispatcher()

@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.answer(f"Assalomu Alaykum botga xush kelibsiz,{msg.from_user.full_name},{msg.from_user.id},@{msg.from_user.username}")

@dp.message(Command("help"))
async def help_handler(msg:Message):
    await msg.answer("Bu bot nB-2907 gruhi uchun telegram bot aiogram orqali o'rganish uchun ochilgan bu yerda harxil commandlar bor hozirchamavjudlari yozildai keyinchalik qoshib boramiz:\n /start - bu command botni ishga tushurish uchun!\n /help-bu command botdan qanday foydalanishni o'rgatadi!\n Uzbekistan-Malumot beradi\n Spain-Malumot beradi \n Tashkent-Malumot beradi \n Qozogiston-Malumot beradi \n Qirgiziston-Malumot beradi  \n Tojikiston-Malumot beradi  \n Turkiya-Malumot beradi  \n Rossiya-Malumot beradi  \n Janubiy Korea-Malumot beradi  \n Germaniya-Malumot beradi  \n Python-Malumot beradi  \n Html-Malumot beradi  \n My_data asosiy malumotlari ")

@dp.message(F.text=="Uzbekistan")
async def python_wiki(msg:Message):
    await msg.answer("Input: Uzbekistan  Poytaxt: Toshkent Axoli soni: 37 mln")

@dp.message(F.text=="Tashkent")
async def python_wiki(msg:Message):
    await msg.answer("Input: Tashkent Poytaxt: Uzbekistan Axoli soni: 37 mln")

@dp.message(F.text=="Spain")
async def python_wiki(msg:Message):
    await msg.answer("Input: Spain Poytaxt: Madrid Axoli soni: 51 mln")

@dp.message(F.text=="Qozogiston")
async def python_wiki(msg:Message):
    await msg.answer("Input: Qozogiston Poytaxt: Astana Aholi soni: 20 mln")

@dp.message(F.text=="Qirgiziston")
async def python_wiki(msg:Message):
    await msg.answer("Input: Qirgiziston Poytaxt: Bishkek Aholi soni: 7 mln")

@dp.message(F.text=="Tojikiston")
async def python_wiki(msg:Message):
    await msg.answer("Input: Tojikiston Poytaxt: Dushanbe Aholi soni: 10 mln")

@dp.message(F.text=="Turkiya")
async def python_wiki(msg:Message):
    await msg.answer("Input: Turkiya Poytaxt: Ankara Aholi soni: 85 mln")

@dp.message(F.text=="Rossiya")
async def python_wiki(msg:Message):
    await msg.answer("Input: Rossiya  Poytaxt: Moskva Aholi soni: 146 mln")

@dp.message(F.text=="Janubiy Korea")
async def python_wiki(msg:Message):
    await msg.answer("Input: Janubiy Koreya Poytaxt: Seul Aholi soni: 52 mln")

@dp.message(F.text=="Germaniya")
async def python_wiki(msg:Message):
    await msg.answer("Input: Germaniya Poytaxt: Berlin Aholi soni: 84 mln")

@dp.message(F.text=="Python")
async def python_wiki(msg:Message):
    await msg.answer("Input: python Natija: Python - Yuqori darajali dasturlash tilidir ")
    
@dp.message(F.text=="Html")
async def python_wiki(msg:Message):
    await msg.answer("Input: html Natija: HTML - (Hyper Text Markup Language). Gipermatnlarni formatlash tili")

@dp.message(F.text)
async def text_handler(msg: Message):
    await msg.answer("Siz text yubordingiz")

@dp.message(F.photo)
async def photo_handler(msg: Message):
    await msg.answer("Siz photo yubordingiz")

@dp.message(F.audio)
async def audio_handler(msg: Message):
    await msg.answer("Siz audio yubordingiz")

@dp.message(F.video)
async def video_handler(msg: Message):
    await msg.answer("Siz video yubordingiz")

@dp.message(F.voice)
async def voice_handler(msg: Message):
    await msg.answer("Siz voice yubordingiz")

@dp.message(F.location)
async def location_handler(msg: Message):
    await msg.answer("Siz location yubordingiz")

@dp.message(F.document)
async def document_handler(msg: Message):
    await msg.answer("Siz document yubordingiz")

@dp.message(F.sticker)
async def sticker_handler(msg: Message):
    await msg.answer("Siz sticker yubordingiz")

@dp.message(F.text=="My_data")
async def python_wiki(msg:Message):
    await msg.answer("Input: /my_data Username: @somebody Fullname: John Doe UserID: 242342234")

@dp.message(F.text)
async def text_handler(msg: Message):
    await msg.answer("Siz text yubordingiz")

@dp.message(F.photo)
async def photo_handler(msg: Message):
    await msg.answer("Siz photo yubordingiz")

@dp.message(F.audio)
async def audio_handler(msg: Message):
    await msg.answer("Siz audio yubordingiz")

@dp.message(F.video)
async def video_handler(msg: Message):
    await msg.answer("Siz video yubordingiz")

@dp.message(F.voice)
async def voice_handler(msg: Message):
    await msg.answer("Siz voice yubordingiz")

@dp.message(F.location)
async def location_handler(msg: Message):
    await msg.answer("Siz location yubordingiz")

@dp.message(F.document)
async def document_handler(msg: Message):
    await msg.answer("Siz document yubordingiz")

@dp.message(F.sticker)
async def sticker_handler(msg: Message):
    await msg.answer("Siz sticker yubordingiz")
    
@dp.message()
async def echo(msg:Message):
    await msg.answer(msg.text)


async def main():
    bot=Bot(token="8688178993:AAES71MMwOpUCZFnSibuxZP9KVF11sVT-gw")
    
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
