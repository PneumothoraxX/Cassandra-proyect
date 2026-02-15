from sensor_iot import SensorIOT
import time

if __name__ == "__main__":

    sensor = SensorIOT("S-010")
    try:
        sensor.power_on()
    except KeyboardInterrupt:
        sensor.turn_off() 