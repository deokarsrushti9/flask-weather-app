from flask import Flask, render_template, request
import os
import requests

app = Flask(__name__)

API_KEY = os.getenv('OPENWEATHER_API_KEY')  # Set this in your environment or use a .env file

def get_weather(city):
    if not API_KEY:
        return {'error': 'API key not set. Set OPENWEATHER_API_KEY environment variable.'}
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}"
    try:
        r = requests.get(url, timeout=10)
        data = r.json()
        if r.status_code != 200:
            return {'error': data.get('message', 'Unable to fetch weather')}
        weather = {
            'city': data['name'],
            'country': data['sys'].get('country'),
            'temperature': data['main'].get('temp'),
            'feels_like': data['main'].get('feels_like'),
            'humidity': data['main'].get('humidity'),
            'condition': data['weather'][0].get('description').title(),
            'wind_speed': data['wind'].get('speed')
        }
        return {'data': weather}
    except requests.exceptions.RequestException as e:
        return {'error': str(e)}

@app.route('/', methods=['GET','POST'])
def index():
    weather = None
    error = None
    city = ''
    if request.method == 'POST':
        city = request.form.get('city','').strip()
        if city:
            result = get_weather(city)
            if 'error' in result:
                error = result['error']
            else:
                weather = result['data']
        else:
            error = 'Please enter a city name.'
    return render_template('index.html', weather=weather, error=error, city=city)

if __name__ == '__main__':
    app.run(debug=True)
