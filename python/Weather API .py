#.................................................................................................
#.......................................WEATHER API...............................................
#.................................................................................................



import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QVBoxLayout,QLineEdit,QPushButton
from PyQt5.QtCore import Qt
import requests


class weatherapp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_lable =  QLabel("enter the name of your city!!",self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather",self)        
        self.tempratere_lable = QLabel(self)
        self.emoji = QLabel(self)
        self.description_lable = QLabel(self)
        self.initUI()


    def initUI(self):
        self.setWindowTitle("!!Weather App!!")  

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_lable)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.tempratere_lable)
        vbox.addWidget(self.emoji)
        vbox.addWidget(self.description_lable)

        self.setLayout(vbox)

        self.city_lable.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.city_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tempratere_lable.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.emoji.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description_lable.setAlignment(Qt.AlignmentFlag.AlignCenter)


        self.city_lable.setObjectName("city_lable")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.tempratere_lable.setObjectName("tempratere_lable")
        self.emoji.setObjectName("emoji")
        self.description_lable.setObjectName("description_lable")

        self.setStyleSheet("""
                           QLabel,QPushButton{
                           font-family : calibri;
                           }
                           QLabel#city_lable{
                           font-size :40px;
                           font-style: italic;
                           }
                           QLineEdit#city_input{
                           font-size:40px;
                           }
                           QPushButton#get_weather_button{
                           font-size:40px;
                           font-weight : bold;
                           }
                           QLabel#tempratere_lable{
                           font-size:75px;
                           }
                           QLabel#emoji{
                           font-size:100px;
                           font-family:segoe UI emoji;
                           }
                           QLabel#description_lable{
                           font-size:50px;
                           }
                           """)
        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):

        api_key = "d5b5d10768fd5161d97c8ce0d2cb0337"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"


        try:
                responce = requests.get(url)
                data = responce.json()
                responce.raise_for_status()

                if data["cod"] == 200:
                    self.display_weather(data)

                else :
                    print(data) 

        except requests.exceptions.HTTPError as http_error:
            match responce.status_code:
                case 400:
                    self.display_error("Bad reference :\n Please check your input!!")
                case 401:
                    self.display_error("Unauthorised :\n Invalid 'API' key!!")
                case 403:
                    self.display_error("Forbiden :\n Access is denied!!")
                case 404:
                    self.display_error("Not Found :\n City not found!!")
                case 500:
                    self.display_error("Internal Server error :\n Please try again later!!")
                case 502:
                    self.display_error("Bad Gateway :\n Invalid responce from server!!")
                case 503:
                    self.display_error("Service Unavalible :\n Server is down!!")
                case 504:
                    self.display_error("Gateway Timeout :\n No responce from server!!")
                case _:
                    self.display_error(f"HTTP error occured :\n{http_error}")    
        except requests.exceptions.ConnectionError:
              self.display_error("Connection Error :\n check your internet connection!")                  
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error :\n Connection timed out!")
        except requests.exceptions.TooManyRedirects:
             self.display_error("Too Many Redirects :\n Check your Url!")        
        except requests.exceptions.RequestException as req_error:
            self.display_error("Request Rrror :\n Check your Url!")                

        
    def display_error(self,message):
        self.tempratere_lable.setStyleSheet("font-size:30px;")
        self.tempratere_lable.setText(message)
        self.emoji.clear()
        self.description_lable.clear()


    def display_weather(self,data):
        self.tempratere_lable.setStyleSheet("font-size:75px;")
        temp_k = data["main"]["temp"]
        tem_c = temp_k - 273.15
        weather_id = data["weather"][0]["id"]
        weather_dic =  data["weather"][0]["description"]
        self.tempratere_lable.setText(f"{tem_c:.0f}°C")
        self.emoji.setText(self.display_emoji(weather_id))
        self.description_lable.setText(weather_dic)
    @staticmethod
    def display_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 521:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "🌨️"
        elif 701 <= weather_id <= 741:
            return "🍃"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"  
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return " "








if __name__ == "__main__" :
    app =  QApplication(sys.argv)   
    weather_app = weatherapp()
    weather_app.show()
    sys.exit(app.exec_())