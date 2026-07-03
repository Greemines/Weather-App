
import sys
import os
from unittest import case
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.cityLabel= QLabel("Enter the city name: ", self)
        self.cityInput= QLineEdit(self)
        self.getWeatherButton = QPushButton("Get Weather",self)
        self.temperatureLable = QLabel(self)
        self.emojiLable= QLabel(self)
        self.descriptionLabel = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")
        vbox = QVBoxLayout()
        vbox.addWidget(self.cityLabel)
        vbox.addWidget(self.cityInput)
        vbox.addWidget(self.getWeatherButton)
        vbox.addWidget(self.temperatureLable)
        vbox.addWidget(self.emojiLable)
        vbox.addWidget(self.descriptionLabel)
    
        self.setLayout(vbox)
        self.cityLabel.setAlignment(Qt.AlignCenter)
        self.cityInput.setAlignment(Qt.AlignCenter)
        self.temperatureLable.setAlignment(Qt.AlignCenter)
        self.emojiLable.setAlignment(Qt.AlignCenter)
        self.descriptionLabel.setAlignment(Qt.AlignCenter)

        self.cityLabel.setObjectName("cityLabel")
        self.cityInput.setObjectName("cityInput")
        self.getWeatherButton.setObjectName("getWeatherButton")
        self.temperatureLable.setObjectName("temperatureLable")
        self.emojiLable.setObjectName("emojiLable")
        self.descriptionLabel.setObjectName("descriptionLabel")
        
        self.setStyleSheet("""
            Qlabel, QPushButton 
                           {
                font-family: Arial; 
                color: Blue;
                            }
                           
            QLabel#cityLabel 
                           {
                           font-size: 40px;
                           font-style: italic;
                           }          

            QLineEdit#cityInput 
                           {
                font-size: 40px;
                           }

            QPushButton#getWeatherButton 
                           {
                font-size: 30px;
                font-weight: bold;
                           }
            
            QLabel#temperatureLable 
                           {
                font-size: 75px;
                           }

            QLabel#emojiLable 
                           {
                font-size: 100px;
                font-family: segoe ui emoji;
                           }

            QLabel#descriptionLabel 
                           {
                font-size: 50px;
                           }
                           """)
        self.getWeatherButton.clicked.connect(self.getWeather)


    def getWeather(self):
        
        # 🌟 TEMPORARILY paste your actual raw key text string right here:
        api_key = "2da5b6df55fb48afdacf9232de34f901" 
        
        city = self.cityInput.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        try:    
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.displayWeather(data)
        except requests.exceptions.HTTPError:
            match response.status_code:
                case 400:
                    self.displayError("Bad request error.\nPlease check the city name and try again.")
                case 401:
                    self.displayError("Unauthorized.\nPlease check your API key and try again.")
                case 403:
                    self.displayError("Forbidden.\nAccess Banned")
                case 404:
                    self.displayError("City Not found!\nPlease check the city name and try again.")
                case 500:
                    self.displayError("Internal Server Error.\nPlease try again later.")
                case 502:
                    self.displayError("Bad Gateway.\nInvalid Response from the server. ")
                case 503:
                    self.displayError("Service Unavailable.\nPlease try again later.")
                case 504:
                    self.displayError("Gateway Timeout.\nPlease try again later.")
                case _:
                    self.displayError("An unexpected error occurred.\nPlease try again later.")
        except requests.exceptions.ConnectionError:
            self.displayError("Connection error.\nPlease check your internet connection and try again.")
        except requests.exceptions.Timeout:
            self.displayError("Timeout error.\nPlease try again later.")
        except requests.exceptions.TooManyRedirects:
            self.displayError("Too many redirects.\nPlease try again later.")
        except requests.exceptions.RequestException:
            self.displayError("An error occurred while fetching the weather data. Please try again later.")
        except requests.excepttions.RequestException as req_error:
            self.displayError(f"An error occurred: {req_error}")

    def displayError(self, message):
        self.temperatureLable.setStyleSheet("font-size: 20px; color: red;")
        self.temperatureLable.setText(message)
        self.emojiLable.clear()
        self.descriptionLabel.clear()

    def displayWeather(self, data):
        self.temperatureLable.setStyleSheet("font-size: 35px; color: black;")
        temperatureK = data["main"]["temp"]
        temperatureC = temperatureK - 273.15
        temperatureF = (temperatureC * 9/5) + 32
        print(f"Temperature in Kelvin: {temperatureK}")
        print(f"Temperature in Celsius: {temperatureC}")
        print(f"Temperature in Fahrenheit: {temperatureF}")
        weatherID = data["weather"][0]["id"]
        weatherDesciption = data["weather"][0]["description"]
        self.temperatureLable.setText(f"{temperatureC:.2f} °C / {temperatureF:.2f} °F")
        self.descriptionLabel.setText(weatherDesciption.capitalize())
        self.emojiLable.setText(self.getWeatherEmoji(weatherID))

    @staticmethod
    def getWeatherEmoji(weatherID):
        if 200 <= weatherID < 300:
            return "⛈️"  #thunderstom emoji
        elif 300 <= weatherID < 400:
            return "🌦️"  #drizzle emoji
        elif 500 <= weatherID < 600:
            return "🌧️"  #rain emoji
        elif 600 <= weatherID < 700:
            return "❄️"  #snow emoji
        elif 700 <= weatherID < 800:
            return "🌫️"  # fog emoji
        elif weatherID == 800:
            return "☀️"  #ckear skies
        elif 801 <= weatherID < 900:
            return "☁️"  #clouds
        else:
            return "❓"  #incase of an unknown weather condition  
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec())
