from testing import *
import bme
from mycsv import create_csv
from datetime import datetime
import neo
import numpy as np
from time import sleep
import w1
from zoneinfo import ZoneInfo

def init_all() -> None:
    global bme280
    bme280 = bme.init_bme()
    w1.init_w1()
    neo.init_neo()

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

log = lambda: create_csv(dp)
show = lambda: print(dp)

def super_loop(func = log, t: float = 0) -> None:
    while True:
        for i in range (dp_length):
            dp['time'][i] = get_time()
            dp['temp_w1'][i] = w1.read_w1()
            dp['temp_bme'][i] = bme280.temperature
            dp['humidity'][i] = bme280.relative_humidity
            dp['pressure'][i] = bme280.pressure
            dp['altitude'][i] = bme280.altitude

        func()
        sleep(t)
