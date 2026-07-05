from aiogram.types import (ReplyKeyboardMarkup,
                           KeyboardButton,
                           InlineKeyboardMarkup,
                           InlineKeyboardButton
                           )

keyboard_main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Python")],
    [KeyboardButton(text="JS"), KeyboardButton(text="C#")]
], resize_keyboard=True, input_field_placeholder="Выберите один пункt")

inline = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Python Docs", url="https://docs.python.org/3/")],
    [InlineKeyboardButton(text="JS Docs", url="https://developer.mozilla.org/ru/docs/Web/JavaScript/")],
    [InlineKeyboardButton(text="C# Docs", url="https://learn.microsoft.com/ru-ru/dotnet/csharp/")],
    [InlineKeyboardButton(text="Начать обучение", callback_data="start_learning")]
])

inlineg = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Начать викторину", callback_data="quiz_start")],
    ]
)

ret = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="начать заново?", callback_data="ggg")]
    ])