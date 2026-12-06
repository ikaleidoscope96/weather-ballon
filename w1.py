import glob
import numpy as np
import subprocess

read_w1 = lambda: 0

def init_w1() -> None:
    _ = subprocess.run(['modprobe', 'w1-gpio'])
    _ = subprocess.run(['modprobe', 'w1-therm'])

    global w1_file
    w1_file = glob.glob('/sys/bus/w1/devices/28*')[0] + '/w1_slave'

    global read_w1
    def read_w1() -> float:
        with open(w1_file, 'r') as f:
            lines: list[str] = f.readlines()

        success: bool = lines[0].strip()[-3] == 'YES'
        temp: float = float(lines[1].split('t=')[1]) / 1000

        return temp if success else np.nan


def test_w1():
    global read_w1
    read_w1 = lambda: 0
