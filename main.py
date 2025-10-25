from api_clients.currency import currency_exchange
from api_clients.places import getting_places
from api_clients.translate import translation
from api_clients.weather import weather_data
from utils.error_handling import handle_errors

def main():
    city = input("Enter the City: ")
    data=weather_data(city)
    print(f"Current temp is {data['temperature']} and condition is {data['condition']}")


    places = getting_places(city)
    print("Top places to visit")
    for i in places:
        place = i["name"]
        address = i["address"]
        print(f"{place} -- {address}")
        print("---------------------------------------------------------------------------------")


    target_ln = input("Enter the target language: ")
    while True:
        text = input("Enter the text to be translated: ")
        if text == "exit":
            break        
        translation_data = translation(text,target_ln)
        print(f"{text} translates to {translation_data}")

    from_currency = input("Enter your currency: ").upper()
    to_currency = input("Enter the target currency: ").upper()
    amount = input("How much you want to convert: ")
    currency_data = currency_exchange(from_currency, to_currency, amount=int(amount))
    print(currency_data)
     

if __name__=="__main__":
    main()