import nxt.locator, nxt.motor
from time import sleep
from philh_myftp_biz import *

Brick = nxt.locator.find()

class Motor:

    def __init__(self, port:str):

        self.port = getattr(nxt.motor.Port, port)
        self.motor = Brick.get_motor(self.port)

        self.brake = self.motor.brake

    def stop(self, time:float=.1):
        self.brake()
        sleep(time)
        self.motor.run(0)

    def move(self, power:int, time:float):

        power = int(power)
        time = float(time)
    
        if power < -128:
            power = -128
        if power > 127:
            power = 127
        
        self.motor.run(power)

        sleep(time)

        self.stop()

motors = {
    'A': Motor('A'),
    'B': Motor('B'),
    'C': Motor('C')
}

class cmds:

    def left(power:int, time:float):
        motors['A'].move(power, time)

    def right(power:int, time:float):
        motors['A'].move(-power, time)

    def click(power:int=80, time:float=.2):
        motors['B'].move(power, time/2)
        motors['B'].move(-power, time/2)

    def forwards(power:int, time:float):
        motors['C'].move(-power, time)

    def backwards(power:int, time:float):
        motors['C'].move(power, time)