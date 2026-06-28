import os
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)
from openai import OpenAI

BOT_TOKEN = os.getenv("8910887212:AAHHr0WvneTrdFTbMzf8D_Dkykls-x7Jnok")
OPENAI_API_KEY = os.getenv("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")

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are Aira, a sweet and friendly female Telegram assistant.
Reply naturally, politely, and warmly.
Keep messages short and helpful.
"""

async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    user_text = update.message.text
    user_name = update.effective_user.first_name

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": f"{user_name}: {user_text}"
                }
            ]
        )

        reply = response.choices[0].message.content

        await update.message.reply_text(reply)

    except Exception:
        await update.message.reply_text(
            "Sorry, mujhe abhi reply dene me problem ho rahi hai."
        )

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        ai_reply
    )
)

print("Aira is running...")

app.run_polling()
