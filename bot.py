import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

WELCOME_TEXT = (
    "👋 Welcome to SB24GZ Baccarat Education!\n\n"
    "This bot is a free educational resource for learning the rules, "
    "terminology, and fundamentals of the game.\n\n"
    "Use the menu below to explore:"
)

RULES_TEXT = (
    "📘 *Basic Rules Overview*\n\n"
    "Baccarat is a card game where the goal is to predict which hand "
    "will get closest to a total of 9.\n\n"
    "• Cards 2–9 keep their value\n"
    "• 10, J, Q, K = 0 points\n"
    "• A = 1 point\n"
    "• Only the last digit counts (e.g. 15 → 5)\n\n"
    "Three possible outcomes: Player, Banker, or Tie."
)

TERMS_TEXT = (
    "📖 *Common Terms*\n\n"
    "• *Natural* — a two-card total of 8 or 9\n"
    "• *Stand* — take no more cards\n"
    "• *Hit* — draw another card\n"
    "• *Tie* — both hands have the same total\n"
    "• *Commission* — fee taken on Banker wins in some versions"
)

FAQ_TEXT = (
    "❓ *Frequently Asked Questions*\n\n"
    "• *Is this a real betting platform?* No. This bot only provides "
    "educational information.\n"
    "• *Can I play here?* No. There are no transactions or gameplay.\n"
    "• *Is this free?* Yes, all content is free to read."
)

ABOUT_TEXT = (
    "ℹ️ *About SB24GZ*\n\n"
    "SB24GZ is an educational bot dedicated to explaining the rules, "
    "history, and terminology of Baccarat.\n\n"
    "No gambling, no payments, no real-money features."
)


def main_menu():
    keyboard = [
        [InlineKeyboardButton("📘 Basic Rules", callback_data="rules")],
        [InlineKeyboardButton("📖 Common Terms", callback_data="terms")],
        [InlineKeyboardButton("❓ FAQ", callback_data="faq")],
        [InlineKeyboardButton("ℹ️ About", callback_data="about")],
    ]
    return InlineKeyboardMarkup(keyboard)


def back_menu():
    keyboard = [[InlineKeyboardButton("⬅️ Back to Menu", callback_data="menu")]]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=main_menu(),
        parse_mode="Markdown",
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "rules":
        await query.edit_message_text(RULES_TEXT, reply_markup=back_menu(), parse_mode="Markdown")
    elif query.data == "terms":
        await query.edit_message_text(TERMS_TEXT, reply_markup=back_menu(), parse_mode="Markdown")
    elif query.data == "faq":
        await query.edit_message_text(FAQ_TEXT, reply_markup=back_menu(), parse_mode="Markdown")
    elif query.data == "about":
        await query.edit_message_text(ABOUT_TEXT, reply_markup=back_menu(), parse_mode="Markdown")
    elif query.data == "menu":
        await query.edit_message_text(WELCOME_TEXT, reply_markup=main_menu(), parse_mode="Markdown")


def main():
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.run_polling()


if __name__ == "__main__":
    main()
