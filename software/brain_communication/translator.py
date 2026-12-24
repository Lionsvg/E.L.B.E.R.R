from system.config import *
from .commands import commands, device_addresses

def translate(buffer):

    formatted_data = ""

    #commands and addresses are dictionary lookups, which "case" can't use as patterns
    source = buffer[0] #get the message author following brain_protocol.md
    if source == device_addresses["ESP32"]:
        formatted_data += "ESP32 sent you "

    elif source == device_addresses["STM32"]:
        formatted_data += "STM32 sent you "

    else:
        formatted_data += "Unknown source sent you "

    command = buffer[1] #get the command following brain_protocol.md
    if command == commands["status"]:
        formatted_data += "status: "

        match buffer[2]:
            case 0x00:
                formatted_data += "initialized"
            case 0x01:
                formatted_data += "ok"
            case 0x02:
                formatted_data += "SPI error"
            case 0x03:
                formatted_data += "I2C error"
            case 0x04:
                formatted_data += "internal error"
            case 0x05:
                formatted_data += "invalid command"
            case 0x42:
                formatted_data += "unknown error"

    elif command == commands["temperature"]:
        formatted_data += "skull temperature: " + str(int(buffer[2])) + " degrees celsius"

    elif command == commands["skull_state"]:
        formatted_data += "skull is: "

        match buffer[2]:
            case 0x00:
                formatted_data += "unknown"
            case 0x01:
                formatted_data += "closed"
            case 0x02:
                formatted_data += "not stable"
            case 0x03:
                formatted_data += "opened"

    elif command == commands["surrounding_ap"]:
        formatted_data += "there are " + str(int(buffer[2])) + " Wifi APs around you"

    packet = {"role": INTERNAL_SYSTEM, "content":formatted_data}


    return packet