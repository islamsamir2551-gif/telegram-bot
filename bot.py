from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp
import os

TOKEN = "8624951803:AAEs-8OviUMI-b6UOF2pF67elQRucdAUvBQ"

keyboard = [
    ["TikTok", "YouTube"],
    ["Instagram", "Facebook"]
]

reply_keyboard = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "اختار الموقع أو ابعت لينك الفيديو",
        reply_markup=reply_keyboard
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "TikTok":
        await update.message.reply_text("ابعت رابط فيديو من تيك توك")
        return

    elif text == "YouTube":
        await update.message.reply_text("ابعت رابط فيديو من يوتيوب")
        return

    elif text == "Instagram":
        await update.message.reply_text("ابعت رابط فيديو من انستجرام")
        return

    elif text == "Facebook":
        await update.message.reply_text("ابعت رابط فيديو من فيسبوك")
        return

    if "http" not in text:
        return

    await update.message.reply_text("جاري تحميل الفيديو...")

    ydl_opts = {
        'format': 'best',
        'outtmpl': 'video.%(ext)s'
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(text, download=True)
            filename = ydl.prepare_filename(info)

        await update.message.reply_video(video=open(filename, 'rb'))

        os.remove(filename)

    except:
        await update.message.reply_text("حصل خطأ في تحميل الفيديو")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot is running...")
app.run_polling()