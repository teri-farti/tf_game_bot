from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# PROJECT DATA

WEBSITE = "https://teri-farti.github.io/tf_game_page/"
GITHUB = "https://github.com/teri-farti"

CRYPTO = {
    "EVM (ETH / USDT / BNB / MATIC)": "0x7a6D3A943fb0b83aeF9adfA01899a175daecbBBF",
    "Solana": "3CAUvQYbE4kKQvaVErHvxBMPCxvvRYsYt4FpvdUZsYTq",
    "TON": "UQDogqc3a9oA5nD5PUSBtkTqkOVMgHwLx5zGIYFQosZ68SBQ",
    "TRON (TRC20)": "TM8YHpAs9HUFF6MAPvukdUxqax233nRBQZ",
    "Stellar (XLM)": "GAQJG6576Q6OR3HPB6JDFN4K7VF4QH5YBLM6MXKZEEWKLNO6LJ72BQAZ",
    "Bitcoin": "bc1qvu9vu6s9snfs5n7cytf2hqhkasg9qamwcyumpq",
}

# LANGUAGE PACKS

TEXT = {
    "ru": {
        "start": (
            "tf_game\n\n"
            "Официальный информационный бот проекта teri farti.\n"
            "Поддержка двух языков: RU / EN.\n"
        ),
        "links": f"🌐 Website: {WEBSITE}\n💾 GitHub: {GITHUB}",
        "crypto_header": "Поддержать разработку можно через крипто‑кошельки:\n",
        "dev": (
            "Developer: teri-farti — tf_game\n"
            f"Website: {WEBSITE}\n"
            f"GitHub: {GITHUB}"
        ),
        "lang_set": "Язык установлен: Русский",
    },

    "en": {
        "start": (
            "tf_game\n\n"
            "Official information bot of the teri farti studio.\n"
            "Supports two languages: RU / EN.\n"
        ),
        "links": f"🌐 Website: {WEBSITE}\n💾 GitHub: {GITHUB}",
        "crypto_header": "You can support development via crypto wallets:\n",
        "dev": (
            "Developer: teri-farti — tf_game\n"
            f"Website: {WEBSITE}\n"
            f"GitHub: {GITHUB}"
        ),
        "lang_set": "Language set: English",
    }
}

# USER LANGUAGE STORAGE

user_lang = {}


def get_lang(uid):
    return user_lang.get(uid, "ru")


# INLINE BUTTONS

def main_menu(lang):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🌐 Website", callback_data="website")],
        [InlineKeyboardButton("💾 GitHub", callback_data="github")],
        [InlineKeyboardButton("💰 Crypto", callback_data="crypto")],
        [InlineKeyboardButton("👤 Developer", callback_data="dev")],
        [
            InlineKeyboardButton("🇷🇺 RU", callback_data="lang_ru"),
            InlineKeyboardButton("🇬🇧 EN", callback_data="lang_en")
        ]
    ])


# HANDLERS

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = get_lang(update.effective_user.id)
    await update.message.reply_text(TEXT[lang]["start"], reply_markup=main_menu(lang))


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    uid = query.from_user.id
    lang = get_lang(uid)

    if query.data == "website":
        await query.edit_message_text(TEXT[lang]["links"], reply_markup=main_menu(lang))

    elif query.data == "github":
        await query.edit_message_text(TEXT[lang]["links"], reply_markup=main_menu(lang))

    elif query.data == "crypto":
        msg = TEXT[lang]["crypto_header"]
        for name, addr in CRYPTO.items():
            msg += f"\n{name}:\n{addr}\n"
        await query.edit_message_text(msg, reply_markup=main_menu(lang))

    elif query.data == "dev":
        await query.edit_message_text(TEXT[lang]["dev"], reply_markup=main_menu(lang))

    elif query.data == "lang_ru":
        user_lang[uid] = "ru"
        await query.edit_message_text(TEXT["ru"]["lang_set"], reply_markup=main_menu("ru"))

    elif query.data == "lang_en":
        user_lang[uid] = "en"
        await query.edit_message_text(TEXT["en"]["lang_set"], reply_markup=main_menu("en"))


# MAIN

def main():
    TOKEN = ""

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("tf_game bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()