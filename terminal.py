from __init__ import *

while True:
    
    cmd, *args = input(' >').lower().split(' ')

    getattr(cmds, cmd) (*args)