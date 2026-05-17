from telegram.ext import Application, MessageHandler, filters
from telegram import Update
from telegram.ext import ContextTypes

BOT_TOKEN = "8873532712:AAFSzp2kupy7-TNH5KCcStD0I5DFtZO6ZXE"

async def balas(update: Update, context: ContextTypes.DEFAULT_TYPE):
pesan = update.message.text
await update.message.reply_text(f"Halo bro 😎\nPesan kamu: {pesan}")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT, balas))

print("Bot aktif...")
app.run_polling()
