CREATE_USERS_TABLE = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER NOT NULL UNIQUE,
        username TEXT
    )
"""

CREATE_QUESTIONS_TABLE = """
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question_text TEXT NOT NULL,
        correct_answer TEXT NOT NULL
    )
"""

CREATE_RESULTS_TABLE = """
    CREATE TABLE IF NOT EXISTS results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        questions_id INTEGER NOT NULL,
        is_correct BOOLEAN NOT NULL DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (questions_id) REFERENCES questions(id) ON DELETE CASCADE
    )
"""

GET_USER_BY_TG_ID = 'SELECT * FROM users WHERE telegram_id = ?'

INSERT_USER = 'INSERT OR IGNORE INTO users (telegram_id, username) VALUES (?, ?)'

UPDATE_USER_USERNAME = 'UPDATE users SET username = ? WHERE telegram_id = ?'

DELETE_USER = 'DELETE FROM users WHERE telegram_id = ?'



INSERT_RESULT = """
    INSERT INTO results (user_id, questions_id, is_correct) VALUES (?, ?, ?)
"""

GET_SCORE_BY_USER_ID = """
    SELECT COUNT(*) AS total, SUM(is_correct) AS correct FROM results WHERE user_id = ?
"""



INSERT = "INSERT INTO questions (question_text, correct_answer) VALUES (?, ?)"

SELECT_ALL = "SELECT id, question_text, correct_answer FROM questions"

DELETE = "DELETE FROM questions WHERE id = ?"

GET_TOP_USERS = "SELECT users.username, users.telegram_id, COUNT(results.id) AS correct FROM results AS r JOIN users ON user.id = r.user_id WHERE r.is_correct = 1 GROUP BY r.user_id ORDER BY correct DESC LIMIT 3"