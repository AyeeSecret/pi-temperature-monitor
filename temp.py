
import Adafruit_DHT
import time

DHT_SENSOR = Adafruit_DHT.DHT11
DHT_PIN = 4
TEMP_THRESHOLD = 27


def c2f(temperature):
   return temperature * 9/5.0 + 32
def ask():
   while True:
      choice = input("Show temp in celsius or fahrenheit? type c or f : ")
      if choice == "f":
         return "f"
      elif choice == "c":
         return "c"
      else:
         print("please type c or f")
hi = ask()
try:
   while True:
      humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
      if temperature is None or humidity is None:
         time.sleep(2)
         continue 
      else:
         if hi == "f":
            final = str(c2f(temperature))+ "*F"
         elif hi == "c":
            final = str(temperature) + "*C"
      print("Temp: " + str(final) + ", Humidity: " + str(humidity) + "%")
except KeyboardInterrupt:
   print("      U touched the keyboard, stopping program :( see u later")


