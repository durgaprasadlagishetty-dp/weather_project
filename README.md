# Weather Forecast Application

A web-based weather application built using **Python, Django, HTML, CSS,
and a Weather API**. Users can enter a city name and view its current
weather information.

## Features

-   Search weather by city name
-   Display current temperature
-   Show weather condition and description
-   Display humidity and wind speed (if provided by the API)
-   Simple and responsive user interface
-   Fetch live weather information using a weather API

## Tech Stack

-   **Backend:** Python, Django
-   **Frontend:** HTML, CSS, Bootstrap (if used)
-   **API:** Weather API (for example, OpenWeatherMap)
-   **Tools:** VS Code, Git, GitHub

## Project Structure

``` text
weather_project/
│
├── manage.py
├── requirements.txt
├── README.md
│
├── weather_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── weather/
    ├── migrations/
    ├── templates/
    │   └── weather/
    │       └── index.html
    ├── static/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    └── urls.py
```

> Update the structure above to match your actual project folders and
> filenames.

## Installation and Setup

### 1. Clone the repository

``` bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

### 2. Create and activate a virtual environment

**Windows:**

``` bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

If you do not have a `requirements.txt` file yet, install Django and
Requests:

``` bash
pip install django requests
```

Then create the file:

``` bash
pip freeze > requirements.txt
```

### 4. Configure your Weather API key

1.  Create an account with your chosen weather API provider and generate
    an API key.
2.  In your Django project, configure the key using an environment
    variable or a `.env` file.
3.  Update your API request code to read the key from that
    configuration.

Example using an environment variable in Python:

``` python
import os

API_KEY = os.getenv("WEATHER_API_KEY")
```

Set the variable in Windows PowerShell:

``` powershell
$env:WEATHER_API_KEY="your_api_key"
```

Set it in macOS / Linux:

``` bash
export WEATHER_API_KEY="your_api_key"
```

**Important:** Never upload your real API key, passwords, or secret
settings to GitHub. Add `.env` to your `.gitignore` file.

Example `.gitignore` entries:

``` gitignore
venv/
__pycache__/
*.pyc
.env
db.sqlite3
```

### 5. Apply database migrations

``` bash
python manage.py migrate
```

### 6. Run the Django development server

``` bash
python manage.py runserver
```

Open this address in your browser:

``` text
http://127.0.0.1:8000/
```

## How to Use

1.  Start the Django server.
2.  Open the application in your browser.
3.  Enter the name of a city in the search field.
4.  Submit the search.
5.  View the weather information returned by the API.

## API Information

This application connects to a weather service to retrieve weather data.
Add the provider name and API documentation link used in your
implementation.

Example: [OpenWeatherMap API](https://openweathermap.org/api)

## Screenshots

Add screenshots of your application here after running it.

``` markdown
![Weather application home page](screenshots/home.png)
![Weather search result](screenshots/weather-result.png)
```

Create a `screenshots` folder in your repository and place your image
files inside it. Remove this section if you do not have screenshots.

## Future Enhancements

-   Show a multi-day weather forecast
-   Display weather icons
-   Add recent city searches
-   Show weather information for the user's location
-   Improve mobile responsiveness

## Author

**Your Name**

-   GitHub: [Your GitHub Profile](https://github.com/YOUR-USERNAME)

------------------------------------------------------------------------

If you find this project useful, feel free to star the repository.

