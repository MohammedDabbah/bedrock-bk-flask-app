from flask import render_template, request
from server.services.movie_service import movie_service


def home():
    return render_template("index.html")


def ask_movie_question():
    question = request.form.get("question", "").strip()
    answer = movie_service.get_movie_answer(question)

    return render_template(
        "index.html",
        answer=answer,
        question=question
    )