import requests
from django.shortcuts import render

def home(request):

    weather_data = None
    error = None

    if request.method == 'POST':

        city = request.POST.get('city')

        api_key = 'e8fc235f9d3ca8170a2f6d08def9ebe6'

        url = (
            f'https://api.openweathermap.org/data/2.5/weather'
            f'?q={city}&appid={api_key}&units=metric'
        )

        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()

            weather_data = {
                'city': data['name'],
                'temperature': data['main']['temp'],
                'humidity': data['main']['humidity'],
                'description': data['weather'][0]['description'],
                'wind': data['wind']['speed'],
            }

        else:
            error = 'City not found! Please try again.'

    return render(request, 'weather.html', {
        'weather': weather_data,
        'error': error
    })