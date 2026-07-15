from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from src.question import QUESTIONS
from src.keyboards import keyboard_main, inline, inlineg, ret
from db.users import get_user, create_user
from db.results import get_score
from db.questions import add_question, get_all_questions, delete_question
from db.stats import top_users

router = Router()

class Quiz(StatesGroup):
    waiting_answer = State()

@router.message(CommandStart())
async def cmd_start(message: Message):
    user = create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username or "Аноним"
    )
    await message.answer(
        f'Привет {message.from_user.first_name}! Выбери один язык программирования для своего обучения! если незнаешь какой выбрать используй команду /help.'
    )
    # await message.answer('Привет! Я бот которого создали для обучения и понимания того как работают боты')

@router.message(Command('rating'))
async def cmd_rating(message: Message):
    get_top = top_users()
    if not get_top:
        await message.answer('еще нету')
        return
    text = 'топ 3 пользователя\n\n'
    for i, rows in enumerate(get_top):
        username = rows['username'] or rows['telegram_id']
        text += f'{i}: {username} - {rows['correct']} правильных ответов'
    await message.answer(text)

class DELquestion(StatesGroup):
    DEL = State()
@router.message(Command('del'))
async def delete_question(message: Message, state: FSMContext):
    await state.set_state(DELquestion.DEL)
    await message.answer('введите айди вопроса для удаления:')

@router.message(DELquestion.DEL)
async def get_id(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Введите только число")
        return

    question_id = int(message.text)

    delete_question(question_id)

    await state.clear()
    await message.answer("Вопрос был удален")

class AddQuestionState(StatesGroup):
    question = State()
    answer = State()

@router.message(Command('add'))
async def addd_question(message: Message, state: FSMContext):
    await state.set_state(AddQuestionState.question)
    await message.answer("Введите вопрос:")

@router.message(AddQuestionState.question)
async def get_question(message: Message, state: FSMContext):
    await state.update_data(question_text=message.text.strip().lower())

    await state.set_state(AddQuestionState.answer)
    await message.answer("правильный ответ:")

@router.message(AddQuestionState.answer)
async def get_answer(message: Message, state: FSMContext):
    data = await state.get_data()

    add_question(
        question_text=data["question_text"],
        correct_answer=message.text.strip().lower()
    )

    await state.clear()
    await message.answer("Вопрос успешно добавлен!")


@router.message(Command('list'))
async def list_command(message: Message):
    
    formatted_list = []
    counter = 1  
    
    for row in get_all_questions():
        line = f"{counter}. id: {row['id']}, questions_text: {row['questions_text']}, correct_answer: {row['correct_answer']}"
        formatted_list.append(line)
        counter += 1
    
    if not formatted_list:
        await message.answer("В базе данных пока нет вопросов.")
    else:
        await message.answer("\n".join(formatted_list))

@router.callback_query(F.data == "my_score")
async def my_score(callback: CallbackQuery):
    user = get_user(
        telegram_id=callback.from_user.id
    )

    if not user:
        await callback.answer('User Not Found', show_alert=True)
        return
    
    data = get_score(
        user_id=user["id"]
    )
    await callback.answer('')
    await callback.message.answer(f'Твой счет: {data["correct"] or 0}/{data["total"] or 0}', show_alert=True)

@router.message(Command('game'))
async def cmd_game(message: Message):
    await message.answer("Выберите один пункт", reply_markup=inlineg)

@router.callback_query(F.data == "quiz_start")
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer('Вы готовы?', show_alert=True)
    await state.update_data(index=0, score=0)
    await state.set_state(Quiz.waiting_answer)      # переходим в состояние waiting_answer
    await callback.message.answer(f"Вопрос 1: {QUESTIONS[0]['q']}")


# Принимаем ответ - хендлер сработает ТОЛЬКО в состоянии witing_anwser

@router.message(Quiz.waiting_answer)
async def handle_answer(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data["score"]

    if message.text.lower() == QUESTIONS[index]['a']:
        score += 1
        await message.answer("Правильно! +1")
    else:
        await message.answer(f"Неверно! Правильынй ответ: {QUESTIONS[index]['a']}")
    
    index += 1
    if index >= len(QUESTIONS):
        await message.answer(f"Конец! Счет: {score}/{len(QUESTIONS)}", reply_markup=ret )
        await state.clear()
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index+1}: {QUESTIONS[index]['q']}")

@router.callback_query(F.data == 'ggg')
async def returnn(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Вы начали заново", show_alert=True)
    await state.update_data(index=0, score=0)
    await state.set_state(Quiz.waiting_answer)
    await callback.message.answer(f"Вопрос 1: {QUESTIONS[0]['q']}")

@router.message(Command('about'))
async def about(message: Message):
    await message.answer('Бот сделан для обучения того как создавать тг ботов')

@router.message(F.text.lower() == "группа")
async def get_group(message: Message):
    await message.answer("Твоя Группа 67-2")

@router.message(F.text == "Python")
async def python(message: Message):
    await message.answer("""
Python
Что это: Язык с очень простым и читабельным синтаксисом, похожим на английский.
Где применяется: Нейросети, аналитика данных (Data Science), бэкенд (серверная часть сайтов), автоматизация рутины.
В двух словах: Самый быстрый старт для новичка, минимум лишнего кода.
""")

@router.message(F.text == "JS")
async def python(message: Message):
    await message.answer("""
JavaScript (JS)
Что это: Основной язык интернета. Всё, что «шевелится» на сайте (кнопки, анимация, всплывающие окна), работает на JS.
Где применяется: Веб-разработка (браузеры и серверы на Node.js), кроссплатформенные мобильные приложения.
В двух словах: Необходим, если хочешь делать сайты, которые взаимодействуют с пользователем.
""")

@router.message(F.text == 'C#')
async def python(message: Message):
    await message.answer("""
C# (Си Шарп)
Что это: Строгий, объектно-ориентированный язык от Microsoft. Требует дисциплины в написании кода.
Где применяется: Разработка игр (основной язык в Unity), корпоративное ПО, приложения под Windows.
В двух словах: Надежный, мощный, стандарт для индустрии игр и серьезного бизнеса.
""")

@router.message(F.text.lower() == "пока")
async def bye(message: Message):
    await message.answer("прощай, жду твоего возвращения")

# Обработчик команды /help
@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Выберите язык или начните обучение:", reply_markup=inline)

@router.callback_query(F.data == "start_learning")
async def start_learning_alert(callback: CallbackQuery):
    await callback.answer(text="Начинаем обучение", show_alert=True)

@router.message()
async def echo(message: Message):
    await message.answer(f"ты написал: {message.text}")