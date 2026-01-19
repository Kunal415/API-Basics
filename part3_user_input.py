import requests

def validate_number(value):
    return value.isdigit()

def get_weather():
    city_coords = {
        "delhi": (28.61, 77.23),
        "mumbai": (19.07, 72.87),
    }

    city = input("Enter city name: ").lower()
    if city not in city_coords:
        print("City not supported")
        return

    lat, lon = city_coords[city]
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True
    }

    response = requests.get(url)
    data = response.json()
    print("Temperature:", data["current_weather"]["temperature"], "°C")

def search_todos():
    status = input("Completed? (true/false): ").lower()
    url = "https://jsonplaceholder.typicode.com/todos"
    response = requests.get(url, params={"completed": status})
    todos = response.json()
    print(f"Found {len(todos)} todos")

def main():
    while True:
        print("\n1. Weather\n2. Search Todos\n3. Exit")
        choice = input("Choice: ")

        if choice == "1":
            get_weather()
        elif choice == "2":
            search_todos()
        elif choice == "3":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
