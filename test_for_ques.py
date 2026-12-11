from random import randint

from flask import Flask, redirect, render_template, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm         # Импортируйте нужные классы.
# Импортируйте нужные классы.
from wtforms import StringField, TextAreaField, SubmitField
# Импортируйте нужные классы.
from wtforms.validators import Length, DataRequired


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
app.config['SECRET_KEY'] = 'AKSDFAWEFAWFDWV'
db = SQLAlchemy(app)


class Story(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    text = db.Column(db.Text, nullable=False)


class StoryForm(FlaskForm):
    # Опишите поля формы:
    title = StringField('Заголовок', validators=[Length(1, 128), DataRequired(
        message='Обязательное поле')])  # Обязательное, не более 128 символов.
    # Обязательное.
    text = TextAreaField('Текст', validators=[
                         DataRequired(message='Обязательное поле')])
    submit = SubmitField('Опубликовать')  # Надпись на кнопке — «Опубликовать».


@app.route('/')
def index_view():
    stories = Story.query.all()
    return render_template('stories.html', stories=stories)


@app.route('/add', methods=['GET', 'POST'])  # Укажите разрешённые HTTP-методы.
def add_view():
    form = StoryForm()
    if form.validate_on_submit():
        story = Story(
            title=form.title.data,
            text=form.text.data
        )
        db.session.add(story)
        db.session.commit()
        return redirect(url_for('index_view'))
    return render_template('add.html', form=form)


@app.route('/story')
def random_story_view():
    stories_count = Story.query.count()
    random_story = Story.query.get_or_404(
        randint(1, stories_count)
    )
    return render_template('random.html', story=random_story)
