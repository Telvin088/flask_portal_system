from flask import Blueprint, render_template, Response, redirect, url_for
from .forms import StudentSignupForm, StudentLoginForm
from .models import Student
from . import db

main = Blueprint("main", __name__)


@main.route("/")
def login():
    form = StudentLoginForm()
    if form.validate_on_submit():
        pass
    return render_template("auth/login.html", form=form)


@main.route("/signup", methods=["POST", "GET"])
def signup():
    form = StudentSignupForm()
    if form.validate_on_submit():
        student = Student(
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            student_id=form.student_id.data,
            course=form.course.data,
            branch=form.branch.data,
        )
        db.session.add(student)
        db.session.commit()
        return redirect(url_for("main.login"))
    return render_template("auth/signup.html", form=form)
