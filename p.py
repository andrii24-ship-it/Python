import tkinter as tk
import requests
API_KEY = 'ef8942a4e82cfdc3bedd26f9eda29e99'
def weather():
  city = entry.get()
  url = "https://api.openweathermap.org/data/2.5/weather"
  params = {
      "q": city,
      "appid": API_KEY,
      "units": "metric",
      "lang": "ua"
  }
  response = requests.get(url, params=params)
  print(response.status_code)
  print(response.json())
  if response.status_code == 200:
      data = response.json()
      temp = data["main"]["temp"]
      humidity = data["main"]["humidity"]
      description = data["weather"][0]["description"]
      city_name = data["name"]
      result_label.config(
          text=f"Місто: {city_name}\nТемпература: {temp}°C\nВологість: {humidity}%\nОпис: {description}"
      )
  elif response.status_code == 404:
      result_label.config(text="Місто не знайдено")
  elif response.status_code == 401:
      result_label.config(text="Невірний API-ключ")
  else:
      result_label.config(text=f"Помилка: статус-код {response.status_code}")
window = tk.Tk()
window.geometry("300x200")
window.title("Погода")
label = tk.Label(window, text="Введіть місто:")
label.pack(pady=5)
entry = tk.Entry(window, width=30)
entry.pack(pady=5)
button = tk.Button(window, text="Показати погоду", command=weather)
button.pack(pady=5)
result_label = tk.Label(window, text="")
result_label.pack(pady=10)
window.mainloop()
