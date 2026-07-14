from db.database import get_db
from db.queries import INSERT, SELECT_ALL, DELETE


def add_question(text: str, answer: str):
    conn = get_db()
    conn.execute(INSERT, (text, answer))
    conn.commit()
    conn.close()


def get_all_questions():
    conn = get_db()
    cursor = conn.execute(SELECT_ALL)
    questions = cursor.fetchall()
    conn.close()
    return questions


def delete_question(question_id: int):
    conn = get_db()
    conn.execute(DELETE, (question_id,))
    conn.commit()
    conn.close()