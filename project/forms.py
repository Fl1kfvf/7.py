from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import StringField, SelectField, TextAreaField, RadioField, BooleanField
from wtforms.validators import DataRequired, Email, Length

class AstronautForm(FlaskForm):
    surname = StringField('Фамилия', validators=[DataRequired(), Length(min=2, max=50)])
    name = StringField('Имя', validators=[DataRequired(), Length(min=2, max=50)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    education = SelectField('Образование', choices=[
        ('', 'Выберите образование'),
        ('school', 'Среднее образование'),
        ('college', 'Среднее специальное'),
        ('bachelor', 'Бакалавриат'),
        ('master', 'Магистратура'),
        ('phd', 'Аспирантура')
    ], validators=[DataRequired()])
    profession = SelectField('Основная профессия', choices=[
        ('', 'Выберите профессию'),
        ('engineer_researcher', 'Инженер'),
        ('pilot', 'Пилот'),
        ('builder', 'Строитель'),
        ('doctor', 'Врач'),
        ('climatologist', 'Климатолог'),
        ('meteorologist', 'Метеоролог'),
        ('rover_operator', 'Оператор марсохода'),
        ('navigator', 'Штурман'),
        ('drone_pilot', 'Пилот дронов')
    ], validators=[DataRequired()])
    gender = RadioField('Пол', choices=[
        ('male', 'Мужской'),
        ('female', 'Женский')
    ], validators=[DataRequired()])
    motivation = TextAreaField('Мотивация', validators=[
        DataRequired(),
        Length(min=10, max=500)
    ])
    stay_on_mars = BooleanField('Готовы ли остаться?')
    photo = FileField('Фото', validators=[
        FileRequired(),
        FileAllowed(['jpg', 'jpeg', 'png'], 'Только изображения!')
    ])