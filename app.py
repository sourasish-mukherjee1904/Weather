from flask import Flask, render_template, request
import requests

def weather(city):
    api_key = "0d101967d4ca41f77ea254b1159faa21"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        weather_main = data['weather'][0]['main']
        description = data['weather'][0]['description']
        temp = data['main']['temp']
        temp_feels = data['main']['feels_like']
        humidity = data['main']['humidity']
        wind = data['wind']['speed']
        code = data['weather'][0]['icon']
        return weather_main, description, temp, temp_feels, humidity, wind, code, city

app = Flask(__name__)

@app.route('/')
def form():
    return render_template('form.html', response=None)

@app.route('/submit', methods=['POST'])
def submit():
    username = request.form['username']
    response1, response2, response3, response4, response5, response6, response7, response8 = weather(username)
    return render_template('form.html', response1=response1, response2=response2, response3=response3, response4=response4, response5=response5, response6=response6, response7=response7, response8=response8)

if __name__ == '__main__':
    app.run(debug=True)
