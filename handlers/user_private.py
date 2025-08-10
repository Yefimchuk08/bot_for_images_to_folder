from aiogram.types import Message
from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
import common.function as fun
import os
import uuid

router = Router()

# Стан для збереження фото
class SavePhoto(StatesGroup):
    waiting_for_filename = State()

@router.message(CommandStart())
async def command_start(message: Message):
    await message.answer(
        "Привіт! Я бот, який допоможе тобі зберегти твоє зображення у папку.\n"
        "Для початку роботи напиши /save"
    )

@router.message(Command("save"))
async def cmd_save(message: Message):
    await message.answer("Скинь фото, яке треба зберегти у папку.")

@router.message(F.photo)
async def handle_photo(message: Message, state: FSMContext):
    photo = message.photo[-1]
    # Зберігаємо file_id у стані
    await state.update_data(photo_id=photo.file_id)
    await message.answer("Введи назву для файлу:")
    await state.set_state(SavePhoto.waiting_for_filename)

@router.message(SavePhoto.waiting_for_filename, F.text)
async def handle_file_name(message: Message, state: FSMContext):
    data = await state.get_data()
    photo_id = data["photo_id"]
    name = message.text.strip()
    unique_id = str(uuid.uuid4())

    file = await message.bot.get_file(photo_id)
    file_path = os.path.join(fun.folder_name, f"{name}_{unique_id}.jpg")

    await message.bot.download_file(file.file_path, file_path)
    await message.answer(f"Фото збережено у папку: {file_path}")

    # Завершуємо стан
    await state.clear()
