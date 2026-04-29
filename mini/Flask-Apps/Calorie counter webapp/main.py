from flask.views import MethodView
from wtforms import Form, StringField, SubmitField
from flask import Flask, render_template, request
from calorie import Calorie
from temperature import Temperature

app = Flask(__name__)


class HomePage(MethodView):
    def get(self):
        return render_template("index.html")


class CalorieFormPage(MethodView):
    def get(self):
        calorie_form = CalorieForm(request.form)
        return render_template("calories_form_page.html", calorie_form=calorie_form)


    def post(self):
        calorie_form = CalorieForm(request.form)

        temperature = Temperature(country=calorie_form.country.data, city=calorie_form.city.data).get()

        calorie = Calorie(weight=float(calorie_form.weight.data),
                          height=float(calorie_form.height.data),
                          age=float(calorie_form.age.data),
                          temperature=temperature)
        
        calories = calorie.calculate()

        return render_template('calories_form_page.html',
                               calorie_form = calorie_form,
                               calories=calories,
                               result=True)



class CalorieForm(Form):

    weight = StringField("Weight: ")
    height = StringField("Height: ")
    age = StringField("Age: ")
    country = StringField("Country: ")
    city = StringField("City: ")
    button = SubmitField("Calculate")

app.add_url_rule("/", view_func = HomePage.as_view("home_page"))
app.add_url_rule("/calorie_form", view_func = CalorieFormPage.as_view("calorie_form_page"))

app.run(debug=True)




