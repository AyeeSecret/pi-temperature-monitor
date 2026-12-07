import RPi.GPIO as GPIO
import time

# Candidate BCM pins to try (avoids pin 4, which your DHT11 sensor uses)
CANDIDATES = [5, 6, 12, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
HOLD_SECONDS = 1.5
D = 0.00005
CLK = DIO = None


def start():
    GPIO.output(CLK, 1); GPIO.output(DIO, 1); time.sleep(D)
    GPIO.output(DIO, 0); time.sleep(D); GPIO.output(CLK, 0)


def stop():
    GPIO.output(CLK, 0); GPIO.output(DIO, 0); time.sleep(D)
    GPIO.output(CLK, 1); time.sleep(D); GPIO.output(DIO, 1); time.sleep(D)


def wb(byte):
    for i in range(8):
        GPIO.output(CLK, 0)
        GPIO.output(DIO, (byte >> i) & 1)
        time.sleep(D)
        GPIO.output(CLK, 1)
        time.sleep(D)
    GPIO.output(CLK, 0)
    GPIO.setup(DIO, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    time.sleep(D)
    GPIO.output(CLK, 1)
    time.sleep(D)
    GPIO.output(CLK, 0)
    GPIO.setup(DIO, GPIO.OUT)


def show_8888():
    start(); wb(0x40); stop()
    start(); wb(0xC0)
    for _ in range(4):
        wb(0x7F)
    stop()
    start(); wb(0x8F); stop()


GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
print("Watch the 7-segment. When it shows 8888, press Ctrl+C and note the last pair printed.")
try:
    for clk in CANDIDATES:
        for dio in CANDIDATES:
            if clk == dio:
                continue
            CLK, DIO = clk, dio
            GPIO.setup(CLK, GPIO.OUT)
            GPIO.setup(DIO, GPIO.OUT)
            print("Trying CLK={} DIO={}".format(CLK, DIO), flush=True)
            show_8888()
            time.sleep(HOLD_SECONDS)
            GPIO.setup(CLK, GPIO.IN)
            GPIO.setup(DIO, GPIO.IN)
    print("Finished without a match.")
except KeyboardInterrupt:
    print("\nStopped. The last pair printed above is likely your CLK and DIO.")
finally:
    GPIO.cleanup()
