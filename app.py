from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from db import create_table, get_db_connection,get_db_connection1
from python_advanced_data import PYTHON_ADVANCED
from python_intermediate_data import PYTHON_INTERMEDIATE
from python_beginner_data import PYTHON_BEGINNER
from fsd_beginner_data import FSD_BEGINNER
from fsd_intermediate_data import FSD_INTERMEDIATE
from fsd_advanced_data import FSD_ADVANCED
from questions import QUESTIONS, get_random_questions
from attempts import python_attempts, fsd_attempts
from questions_fsd import QUESTIONS_FSD, get_random_questions_fsd

app = Flask(__name__)
app.secret_key = "secret123"

create_table()

@app.route("/", methods=["GET", "POST"])
def login_register():
    error = ""
    action = request.args.get("action", "login")

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        action = request.form["action"]

        conn = get_db_connection()
        cursor = conn.cursor()

        if action == "register":
            try:
                cursor.execute(
                    "INSERT INTO users (username, password) VALUES (?, ?)",
                    (username, password)
                )
                conn.commit()
                conn.close()
                return redirect(url_for("login_register"))
            except sqlite3.IntegrityError:
                error = "Username already exists"

        else:  # login
            cursor.execute(
                "SELECT * FROM users WHERE username=? AND password=?",
                (username, password)
            )
            user = cursor.fetchone()
            conn.close()

            # if user:
            #     session['user_id'] = user[0]
            #     session['username'] = user[1]
            #     return redirect(url_for("dashboard"))
            if user:

                session.clear()   # 🔥 Clear previous user session completely

                session['user_id'] = user[0]
                session['username'] = user[1]
                # Reset attempts for new login
                session['python_attempts'] = []
                session['fsd_attempts'] = []
                return redirect(url_for("dashboard"))
            
            else:
                error = "Invalid username or password"

    return render_template("login.html", error=error, action=action)


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/practice")
def practice():
    return render_template("practice.html")

@app.route("/quiz")
def quiz_selection():
    return render_template("quiz_selection.html")


@app.route("/practice/python")
def python_levels():
    return render_template("python_levels.html")

@app.route("/practice/fsd")
def fsd_levels():
    return render_template("fsd_levels.html")

@app.route("/practice/python/advanced")
def advanced():
    return render_template(
        "python_advanced.html",
        questions=PYTHON_ADVANCED,
        show_answers=True
    )

@app.route("/practice/python/intermediate")
def intermediate():
    return render_template(
        "python_intermediate.html",
        questions=PYTHON_INTERMEDIATE,
        show_answers=True
    )

@app.route("/practice/python/beginner")
def beginner():
    return render_template(
        "python_beginner.html",
        questions=PYTHON_BEGINNER,
        show_answers=True
    )

@app.route("/practice/fsd/beginner")
def fsd_beginner():
    return render_template(
        "fsd_beginner.html",
        questions=FSD_BEGINNER,
        show_answers=True
    )

@app.route("/practice/fsd/intermediate")
def fsd_intermediate():
    return render_template(
        "fsd_intermediate.html",
         questions=FSD_INTERMEDIATE,
         show_answers=True
         )

@app.route("/practice/fsd/advanced")
def fsd_advanced():
    return render_template(
        "fsd_advanced.html",
         questions=FSD_ADVANCED,
         show_answers=True
                            )


# python quiz

@app.route('/quiz/python', methods=['GET', 'POST'])
def python_quiz():

    # ---------------- POST (Submit quiz) ----------------
    if request.method == 'POST':
        selected_ids = session.get('selected_question_ids', [])
        score = 0
        correct_answers = []
        user_answers = []

        for i, qid in enumerate(selected_ids):
            q = QUESTIONS[qid]

            user_ans_str = request.form.get(f'q{i}')
            user_ans = int(user_ans_str) if user_ans_str else 0

            user_answers.append(user_ans)
            correct_answers.append(q['answer'])

            if user_ans == q['answer']:
                score += 1

        percentage = (score / len(selected_ids)) * 100

        # Store attempts separately
        python_attempts = session.get('python_attempts', [])
        python_attempts.append(percentage)
        session['python_attempts'] = python_attempts

        # Save data for result page
        session['percentage'] = percentage
        session['last_quiz'] = 'python'
        session['correct_answers'] = correct_answers
        session['user_answers'] = user_answers

        return redirect(url_for('result'))

    # ---------------- GET (Start quiz) ----------------
    random_ids = get_random_questions(5)
    session['selected_question_ids'] = random_ids

    questions_to_show = [QUESTIONS[i] for i in random_ids]

    return render_template(
        'mcq.html',
        questions=questions_to_show,
        quiz_type='python',
        duration=300   # ✅ 5 minute timer added
    )



@app.route('/quiz/fsd', methods=['GET', 'POST'])
def fsd_quiz():

    # --------------- POST (Submit quiz) ----------------
    if request.method == 'POST':
        selected_ids = session.get('selected_question_ids_fsd', [])
        score = 0
        correct_answers = []
        user_answers = []

        for i, qid in enumerate(selected_ids):
            q = QUESTIONS_FSD[qid]

            user_ans_str = request.form.get(f'q{i}')
            user_ans = int(user_ans_str) if user_ans_str else 0

            user_answers.append(user_ans)
            correct_answers.append(q['answer'])

            if user_ans == q['answer']:
                score += 1

        percentage = (score / len(selected_ids)) * 100

        # Store FSD attempts
        fsd_attempts = session.get('fsd_attempts', [])
        fsd_attempts.append(percentage)
        session['fsd_attempts'] = fsd_attempts

        # Save data for result page
        session['percentage'] = percentage
        session['last_quiz'] = 'fsd'
        session['correct_answers'] = correct_answers
        session['user_answers'] = user_answers

        return redirect(url_for('result'))

    # ---------------- GET (Start quiz) ----------------
    random_ids = get_random_questions_fsd(5)
    session['selected_question_ids_fsd'] = random_ids

    questions_to_show = [QUESTIONS_FSD[i] for i in random_ids]

    return render_template(
        'fsd_mcq.html',
        questions=questions_to_show,
        quiz_type='fsd',
        duration=60   # ✅ 5 minute timer added
    )


# -------------result-------------------------


@app.route('/result')
def result():
    percentage = session.get('percentage', 0)
    last_quiz = session.get('last_quiz', '')
    correct_answers = session.get('correct_answers', [])
    user_answers = session.get('user_answers', [])

    if last_quiz == 'python':
        attempts = session.get('python_attempts', [])
        questions_to_show = [QUESTIONS[i] for i in session.get('selected_question_ids', [])]
    elif last_quiz == 'fsd':
        attempts = session.get('fsd_attempts', [])
        questions_to_show = [QUESTIONS_FSD[i] for i in session.get('selected_question_ids_fsd', [])]
    else:
        attempts = []
        questions_to_show = []

    return render_template(
        'result.html',
        percentage=percentage,
        attempts=attempts,
        questions=questions_to_show,
        correct_answers=correct_answers,
        user_answers=user_answers,
        last_quiz=last_quiz
    )

# ---------------- Exit Quiz ----------------
@app.route('/exit_quiz')
def exit_quiz():
    last_quiz = session.get('last_quiz', 'python')
    return redirect(url_for('quiz_selection'))




@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("login_register"))

    user_id = session["user_id"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT username, password FROM users WHERE id=?", (user_id,))
    user = cursor.fetchone()

    conn.close()

    masked_password = ""
    if user and user[1]:
        masked_password = "*" * len(user[1])

    return render_template(
        "profile.html",
        user_name=user[0] if user else "",
        password=masked_password,
        python_attempts=session.get("python_attempts", []),
        fsd_attempts=session.get("fsd_attempts", [])
    )

@app.route("/update_name", methods=["POST"])
def update_name():
    new_name = request.form["new_name"]
    user_id = session["user_id"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET username=? WHERE id=?", (new_name, user_id))
    conn.commit()
    conn.close()

    session["user_name"] = new_name

    return redirect("/profile")    




@app.route("/logout")
def logout():
    user_id = session.get("user_id")

    # ---- First get user from users.db ----
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, username, password FROM users WHERE id=?", (user_id,))
    user = cursor.fetchone()

    # ---- Insert into logout_users.db ----
    if user:
        conn1 = get_db_connection1()
        cursor1 = conn1.cursor()

        cursor1.execute(
            "INSERT INTO logout_users (id, username, password) VALUES (?, ?, ?)",
            (user[0], user[1], user[2])
        )

        conn1.commit()
        conn1.close()

    # ---- Delete from users.db ----
    cursor.execute("DELETE FROM users WHERE id=?", (user_id,))
    conn.commit()
    conn.close()

    session.clear()
    return redirect(url_for("login_register"))



if __name__ == "__main__":
    app.run(debug=True)



