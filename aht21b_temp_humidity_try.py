import time
import board
import adafruit_ahtx0

# אתחול ה-I2C והחיישן
i2c = board.I2C() #0x38
sensor = adafruit_ahtx0.AHTx0(i2c)

while True:
    print(f"\nטמפרטורה: {sensor.temperature:.2f} C")
    print(f"לחות: {sensor.relative_humidity:.2f} %")
    time.sleep(2)
