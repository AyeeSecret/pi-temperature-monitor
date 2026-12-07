import time
import board
import Adafruit_DHT
from adafruit_character_lcd.character_lcd_i2c import Character_LCD_I2C

DHT_SENSOR = Adafruit_DHT.DHT11
DHT_PIN = 4
LCD_ADDRESS = 0x21  # CrowPi I2C LCD (MCP23008)
LCD_COLUMNS = 16
LCD_ROWS = 2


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
lcd = Character_LCD_I2C(i2c, LCD_COLUMNS, LCD_ROWS, address=LCD_ADDRESS)
lcd.backlight = True
lcd.clear()
lcd.message = "Reading sensor..."

try:
    while True:
        humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
        if temperature is None or humidity is None:
            time.sleep(0.1)
            continue

        if unit == "f":
            temp_text = "Temp: {:.1f}F".format(c2f(temperature))
        else:
            temp_text = "Temp: {:.1f}C".format(temperature)
        humidity_text = "Humidity: {:.0f}%".format(humidity)

	# Pad each line to 16 characters so old text gets overwritten
        lcd.message = temp_text.ljust(LCD_COLUMNS) + "\n" + humidity_text.ljust(LCD_COLUMNS)
        time.sleep(2)

except KeyboardInterrupt:
    print("      U touched the keyboard, stopping program :( see u later")
finally:
    lcd.clear()
    lcd.backlight = False
