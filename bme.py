from adafruit_bme280 import basic
import board

def init_bme():
    bme = basic.Adafruit_BME280_I2C(board.I2C())
    bme.sea_level_pressure = 1013.25
    return bme
