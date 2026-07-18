import requests
api_key ='6a61d7fa457ab27706c0d454add5447d'

def main():
    while True:
        city=input("Enter a city: ")
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

            response = requests.get(url)
            data = response.json()
            print(response.status_code)
            print("________________________________________________________")
            print("City:", data["name"])
            print("Temperature:", data["main"]["temp"], "°C")
            print("Weather:", data["weather"][0]["main"])
            print("Description:", data["weather"][0]["description"])
            print("Humidity:", data["main"]["humidity"], "%")
            print("________________________________________________________")
            return
        except:
            print("erro",response.status_code())
            break
if __name__== '__main__':
    main()
    
