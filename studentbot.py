from pathlib import Path
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import CallbackQueryHandler, Application, CommandHandler, ContextTypes
FOLDER = Path(__file__).with_name("notes")
REPLIES = {
    "start": "Hi! Welcome to [Coaching Name] \nThis bot is made to help you learn about our coaching\nTry /timings, /fees, /notes, /contact",
    "timings": "Timings of the Courses\nClass 10th 1 P.M. to 2 P.M.\nClass 11 3 P.M. to 4 P.M.\nClass 12 5 P.M. to 6 P.M.\n",
    "fees": "Courses Provided by us\nClass 10th All Subjects Rs 1000 per month\nClass 11 Maths,Physics,Chemistry Rs 1200 only\nClass 12 Maths,Physics,Chemistry Rs 1400 only\n",
    "contact": "Contact us at 8837424732\nOur Instagram Handle @[insta_handle]\nOur Facebook Handle [facebook handle]",
}

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    command = update.message.text.split()[0][1:].split("@")[0].lower()
    await update.message.reply_text(REPLIES[command])
async def notes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    buttons = [[InlineKeyboardButton(f.name.title(), callback_data=f.name)]
               for f in sorted(FOLDER.glob("*")) if f.is_dir()]
    text = "Choose a subject:" if buttons else "Notes will be added soon."
    await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(buttons))

async def send_notes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    subjects = {f.name: f for f in FOLDER.glob("*") if f.is_dir()}
    files = sorted(subjects[query.data].glob("*.pdf")) if query.data in subjects else []
    if not files:
        await query.message.reply_text("Notes will be added soon.")
    for file in files:
        await query.message.reply_document(document=file, filename=file.name)

app = Application.builder().token("9004119537:AAGMgXPIuapCynoPGSennBzkAodBkAgGLZU").concurrent_updates(True).build()
app.add_handler(CommandHandler(list(REPLIES), reply))
app.add_handler(CommandHandler("notes", notes))
app.add_handler(CallbackQueryHandler(send_notes))
app.run_polling()