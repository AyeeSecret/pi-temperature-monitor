import time
import board
import Adafruit_DHT
from adafruit_ht16k33.segments import Seg7x4

DHT_SENSOR = Adafruit_DHT.DHT11
DHT_PIN = 4
DISPLAY_ADDRESS = 0x70  # CrowPi 4-digit 7-segment (HT16K33)
SHOW_SECONDS = 3        # how long each value stays on screen


def c2f(temperature):
    return temperature * 9 / 5.0 + 32


def ask():
    while True:
        choice = input("Show temp in celsius or fahrenheit? type c or f : ")
        if choice == "f":
            return "f"
        elif choice == "c":
            return "c"
        else:
            print("please type c or f")


unit = ask()

i2c = board.I2C()
display = Seg7x4(i2c, address=DISPLAY_ADDRESS)
display.brightness = 1.0
display.fill(0)

try:
    while True:
        humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
        if temperature is None or humidity is None:
            time.sleep(2)
            continue

        if unit == "f":
            temp_text = "{:>3d}F".format(int(round(c2f(temperature))))  # e.g. " 75F"
        else:
            temp_text = "{:>3d}C".format(int(round(temperature)))       # e.g. " 24C"
        humidity_text = "H{:>3d}".format(int(round(humidity)))           # e.g. "H 45"

        print("Temp: " + temp_text.strip() + ", Humidity: " + str(humidity) + "%")

        display.fill(0)
        display.print(temp_text)
        time.sleep(SHOW_SECONDS)

        display.fill(0)
        display.print(humidity_text)
        time.sleep(SHOW_SECONDS)

except KeyboardInterrupt:
    print("      U touched the keyboard, stopping program :( see u later")
finally:
    display.fill(0)
