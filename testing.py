from dataclasses import dataclass
import w1

ex_nmea = '$GPGGA,092750.000,5321.6802,N,00630.3372,W,1,8,1.03,61.7,M,55.2,M,,*76\r\n'

@dataclass
class Bme:
    temperature: float = 0
    relative_humidity: float = 0
    pressure: float = 0
    altitude: float = 0

bme280 = Bme()
def test_all() -> None:
    w1.test_w1()

