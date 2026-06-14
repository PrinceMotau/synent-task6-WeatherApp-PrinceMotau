from weather import get_weather

def main():
    print('Weather App CLI')

    while True:
        city = input('Enter city name(or quit):\n').strip()
        
        if city.lower() == 'quit':
            print('Goodbye')
            break
            
        if city == '':
            print('Please enter valid city name.')
            continue
        
        get_weather(city)

if __name__=='__main__':
    main()