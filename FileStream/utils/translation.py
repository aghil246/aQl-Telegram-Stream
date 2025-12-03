from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from FileStream.config import Telegram

class LANG(object):

    START_TEXT = """
<b>👋 Hey, </b>{}\n 
<b>I'm a Telegram file download link generator bot.</b>\n
<b>Working on channels and private chats</b>\n
<b>💕 @{}</b>\n"""

    HELP_TEXT = """
<b>How to use me:</b>

• Add me as an admin on your channel
• Send me any document or media file
• I'll provide you with a download link

<b>🔞 Adult content strictly prohibited.</b>\n
<i><b>Report bugs to <a href='https://t.me/aghilalb'>@aghilalb</a></b></i>"""

    ABOUT_TEXT = """
<b>⚜ My Name: {}</b>\n
<b>✦ Version: {}</b>
<b>✦ Updated on: 03-December-2025</b>
<b>✦ Developer: <a href='https://t.me/aghilalb'>@aghilalb</a></b>\n
"""

    STREAM_TEXT = """
<b>📂 File Name:</b> <code>{}</code>\n
<b>📦 File Size:</b> <code>{}</code>\n
<b>📥 Download:</b> <code>{}</code>\n"""

    STREAM_TEXT_X = """
<b>📂 File Name:</b> <code>{}</code>\n
<b>📦 File Size:</b> <code>{}</code>\n
<b>📥 Download:</b> <code>{}</code>\n"""


    BAN_TEXT = "Sorry, you are banned from using me.\n\n**[Contact Developer](tg://user?id={}) They will help you**"


class BUTTON(object):
    START_BUTTONS = InlineKeyboardMarkup(
        [[
            InlineKeyboardButton('Help', callback_data='help'),
            InlineKeyboardButton('About', callback_data='about'),
            InlineKeyboardButton('Close', callback_data='close')
        ],
            [InlineKeyboardButton("📢 Update Channel", url=f'https://t.me/{Telegram.UPDATES_CHANNEL}')]
        ]
    )
    HELP_BUTTONS = InlineKeyboardMarkup(
        [[
            InlineKeyboardButton('Home', callback_data='home'),
            InlineKeyboardButton('About', callback_data='about'),
            InlineKeyboardButton('Close', callback_data='close'),
        ],
            [InlineKeyboardButton("📢 Update Channel", url=f'https://t.me/{Telegram.UPDATES_CHANNEL}')]
        ]
    )
    ABOUT_BUTTONS = InlineKeyboardMarkup(
        [[
            InlineKeyboardButton('Home', callback_data='home'),
            InlineKeyboardButton('Help', callback_data='help'),
            InlineKeyboardButton('Close', callback_data='close'),
        ],
            [InlineKeyboardButton("📢 Update Channel", url=f'https://t.me/{Telegram.UPDATES_CHANNEL}')]
        ]
    )