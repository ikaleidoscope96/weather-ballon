from adafruit_bme280 import basic
import board
from mycsv import create_csv
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
import glob
import neo
import numpy as np
import serial
import subprocess
from time import sleep
from zoneinfo import ZoneInfo

@dataclass
class TestBme:
    temperature: float = 0
    relative_humidity: float = 0
    pressure: float = 0
    altitude: float = 0

bme280: TestBme | basic.Adafruit_BME280_I2C
is_test: bool
ser: serial.Serial
w1_file: str

def read_w1(test: bool) -> float:
    if test:
        return 0.0
    else:
        global w1_file
        with open(w1_file, 'r') as f:
            lines: list[str] = f.readlines()

        success: bool = lines[0].strip()[-3] == 'YES'
        temp: float = float(lines[1].split('t=')[1]) / 1000

        return temp if success else np.nan

def init_w1(test: bool) -> None:
    if not test:
        _ = subprocess.run(['modprobe', 'w1-gpio'])
        _ = subprocess.run(['modprobe', 'w1-therm'])

        global w1_file
        w1_file = glob.glob('/sys/bus/w1/devices/28*')[0] + '/w1_slave'

def init_bme(test: bool):
    if test:
        return TestBme()
    else:
        tmp = basic.Adafruit_BME280_I2C(board.I2C())
        tmp.sea_level_pressure = 1013.25
        return tmp

def init_all(test: bool) -> None:
    global bme280
    global ser
    bme280 = init_bme(test)
    ser = neo.init_neo()
    init_w1(test)

def get_time() -> str :
    tz = ZoneInfo("America/New_York")
    return datetime.now(tz).strftime('%H:%M:%S.%f')

dp_length = 10000
dp: dict[str, np.ndarray] = {
    'time': np.empty(dp_length, dtype=object),
    'temp_w1': np.empty(dp_length),
    'temp_bme': np.empty(dp_length),
    'humidity': np.empty(dp_length),
    'pressure': np.empty(dp_length),
    'altitude': np.empty(dp_length)
}

log:Callable[[], None] = lambda: create_csv(dp)
show:Callable[[], None] = lambda: print(dp)

def super_loop(func: Callable[[], None] = log, t: float = 0) -> None:
    while True:
        for i in range (dp_length):
            dp['time'][i] = get_time()
            dp['temp_w1'][i] = read_w1(is_test)
            dp['temp_bme'][i] = bme280.temperature
            dp['humidity'][i] = bme280.relative_humidity
            dp['pressure'][i] = bme280.pressure
            dp['altitude'][i] = bme280.altitude

        func()
        sleep(t)
