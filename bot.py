import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from sympy import symbols, Eq, solve, sympify
from PIL import Image

TOKEN = os.getenv("BOT_TOKEN", "8531626145:AAFLTgD4b03MMggitDEXC7aNiEWWOu5C7cc")
x = symbols('x')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("مرحبا انا بوت جات تم تصميمه من قبل مهندس التقني كرار عدي")

async def solve_equation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    try:
        if "=" in text:
            left, right = text.split("=")
            eq = Eq(sympify(left), sympify(right))
            solution = solve(eq, x)
            await update.message.reply_text(f"الحل: {solution}")
        else:
            await update.message.reply_text("ارسل المعادلة بصيغة x+5=10")
    except Exception as e:
        await update.message.reply_text(f"حدث خطأ: {e}")

async def photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo_file = await update.message.photo[-1].get_file()
    os.makedirs("photos", exist_ok=True)
    filepath = f"photos/photo_{update.message.message_id}.jpg"
    await photo_file.download_to_drive(filepath)
    from PIL import Image
    img = Image.open(filepath)
    img.save(filepath, quality=50)
    await update.message.reply_text("تم استقبال الصورة وحفظها بعد ضغطها!")

async def file_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file = await update.message.document.get_file()
    os.makedirs("files", exist_ok=True)
    filepath = f"files/{update.message.document.file_name}"
    await file.download_to_drive(filepath)
    await update.message.reply_text(f"تم استقبال الملف: {update.message.document.file_name}")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"أنت كتبت: {update.message.text}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, solve_equation))
app.add_handler(MessageHandler(filters.PHOTO, photo_handler))
app.add_handler(MessageHandler(filters.Document.ALL, file_handler))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

print("البوت يعمل الآن...")
app.run_polling()