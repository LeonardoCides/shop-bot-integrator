import asyncio
import os
import logging
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Importamos nossas funções dos outros arquivos
import database
import payments

load_dotenv()
logging.basicConfig(level=logging.INFO)

bot = Bot(token=os.getenv('TELEGRAM_TOKEN'))
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(text="🛒 Comprar VIP - R$ 50", callback_data="buy_vip"))
    
    await message.answer("Bem-vindo! Escolha seu plano:", reply_markup=builder.as_markup())

@dp.callback_query(lambda c: c.data == "buy_vip")
async def handle_buy(callback: types.CallbackQuery):
    await callback.message.edit_text("⏳ Gerando pagamento...")
    
    # Chama a lógica de pagamento
    link, pref_id = payments.gerar_link_mp("Acesso VIP", 50.00)
    
    # Salva no banco de dados
    database.salvar_pedido(callback.from_user.id, "VIP", 50.00, pref_id)
    
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(text="💳 Pagar Agora", url=link))
    
    await callback.message.edit_text(f"Pedido criado!\nID: {pref_id}\nUse o link abaixo:", reply_markup=builder.as_markup())

async def main():
    database.init_db() # Garante que a tabela existe ao ligar
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())