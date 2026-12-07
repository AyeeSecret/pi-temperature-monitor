import board
from adafruit_ht16k33.segments import Seg7x4

i2c = board.I2C()
display = Seg7x4(i2c, address=0x70)
display.fill(1)
display.print("20.00")