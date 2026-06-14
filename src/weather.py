import requests

API_KEY = '71ab59cf81b697eaf0a505c3667b6fcb'
BASE_URL = 'https://api.openweathermap.org/data/2.5/weather'

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json() 

        if response.status_code == 200:
            city_name = data['name']
            temperatur = data['main']['temp']
            humidity = data['main']['humidity']
            condition = data['weather'][0]['description']

            print('Weather Report\n')
            print(f'City:{city_name}')
            print(f'Temperatur:{temperatur}')
            print(f'Humidity:{humidity}%')
            print(f'Condition:{condition}')
        else:
            print('\nError: City not found or API issue.')
            print(f'Details:{data.get("message","No message")}\n')

    except requests.exceptions.RequestException:
        print('Network error.')

def get_weather(city):
    url = f'{BASE_URL}?q={city}&appid={API_KEY}&units=metric'

    try:
        response= requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
        
            print('Weather Report\n')
            print(f'City:{data["name"]}')
            print(f'Temperatur:{data["main"]["temp"]}')
            print(f'Humidity:{data["main"]["humidity"]}%')
            
        
        elif response.status_code == 404:
            print(f'\n{"City"} not found.')
            
        else:
            print('API error. Status code:{response.status_code}')
        
    except requests.exceptions.ConnectionError:
        print('No internet connection. Please check your network.')

    except requests.exceptions.Timeout:
        print('Request timed out. Try again.')

    except Exception as e:
        print('DEBUG ERROR:')
        print(type(e).__name__)
        print(e)
