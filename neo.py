from enum import Enum
import serial

ex_nmea = '$GPGGA,092750.000,5321.6802,N,00630.3372,W,1,8,1.03,61.7,M,55.2,M,,*76\r\n'

class Message(Enum):
    GGA = 1
    GLL = 2
    GSA = 3
    GSV = 4
    RMC = 5
    VTG = 6
    TXT = 7

def parse_nmea(nmea:str) -> tuple[Message, list[str]]:
    message_type = Message[nmea[3:6]]
    feilds = nmea[7:nmea.find('*')].split(',')

    return message_type, feilds

class NmeaMessage():
    def __init__(self, message_type: Message, feilds: list[str]) -> None:
        self.message_type: Message = message_type
        self.feilds: list[str] = feilds

    def read(self) -> dict[str, str | float] | None:
        match self.message_type:
            case Message.GGA:
                pass
            case Message.GLL:
                pass
            case Message.GSA:
                pass
            case Message.GSV:
                pass
            case Message.RMC:
                pass
            case Message.VTG:
                pass
            case Message.TXT:
                pass

def init_neo() -> serial.Serial:
   return serial.Serial('/dev/serial0')
