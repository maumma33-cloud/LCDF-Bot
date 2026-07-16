import asyncio
from telegram import Bot
from config import BOT_TOKEN, CHANNEL_ID
from countdown import get_countdown

bot = Bot(BOT_TOKEN)
MESSAGE_ID = None

async def main():
    global MESSAGE_ID

    print("Bot iniciado")

    while True:
        texto = get_countdown()

        if MESSAGE_ID is None:
            print("Enviando mensaje...")
            msg = await bot.send_message(
                chat_id=CHANNEL_ID,
                text=texto
            )
            MESSAGE_ID = msg.message_id
        else:
            print("Actualizando...")
            await bot.edit_message_text(
                chat_id=CHANNEL_ID,
                message_id=MESSAGE_ID,
                text=texto
            )

        await asyncio.sleep(60)

asyncio.run(main())