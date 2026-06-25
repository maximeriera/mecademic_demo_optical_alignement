import sys
import os

# Ensure mecademic_demo_app is in the Python path for standalone execution
app_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'mecademic_demo_app'))
if app_path not in sys.path:
    sys.path.insert(0, app_path)

from devices import Device
from typing import Dict
from core.ProductionContext import ProductionContext
import time

from devices import MecaRobot
from devices import ArduinoBoard

try:
    from .manual_actions import *
except ImportError:
    from manual_actions import *
    
JOINT_VEL = 15
CARTLIN_VEL = 100
CARTANG_VEL = 45

def prod_cycle(devices: Dict[str, Device], context: ProductionContext = None):
    """Logic for PROD task."""
    
    mirror:MecaRobot = devices["mirror_robot"]
    dispenser:MecaRobot = devices["dispenser_robot"]
    board:ArduinoBoard = devices["arduino_io"]
    
    mirror.api.SetBlending(100)
    mirror.api.SetJointVel(JOINT_VEL + 10)
    mirror.api.SetCartLinVel(CARTLIN_VEL)
    mirror.api.SetCartAngVel(CARTANG_VEL)

    dispenser.api.SetBlending(100)
    dispenser.api.SetJointVel(JOINT_VEL)
    dispenser.api.SetCartLinVel(CARTLIN_VEL)
    dispenser.api.SetCartAngVel(CARTANG_VEL)
    
    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()

    if context:
        part_index = context.get_variable("part_index", 0) if context else 0
        i = part_index%3 + 1
        context.set_variable("part_index", (part_index) % 3, force=True)
    else:
        i = 1

    cmd = f"optic{i}_pick"
    mirror.api.StartProgram(cmd)
    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()

    mirror.api.Delay(1)
    cmd = f"alignment{i}"
    mirror.api.StartProgram(cmd)
    # mirror.api.Delay(0)
    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()

    dispenser.api.StartProgram('dispensing')
    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()

    dispenser.api.StartProgram('curing1')
    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()

    board.api.digital[8].write(1)

    dispenser.api.StartProgram('curingLED')
    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()

    board.api.digital[8].write(0)

    dispenser.api.StartProgram('curing2')
    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()

    cmd = f"optic{i}_place"
    mirror.api.StartProgram(cmd)
    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()
    
    part_count = context.get_variable("part_count", 0) if context else 0
    
    if context:
        context.set_variable("part_count", part_count + 1, force=True)
    return
    
    return

if __name__ == '__main__':
    import os
    from core.ApplicationController import ApplicationController

    print("Running standalone test for prod_cycle...")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, "config.yaml")
    context_path = os.path.join(script_dir, "production_context.yaml")

    # 1. Initialize ApplicationController to parse real configs and create device objects
    app_ctrl = ApplicationController(
        config_path=config_path,
        production_context_path=context_path
    )

    try:
        # Optional: uncomment to actually communicate with hardware
        app_ctrl.initialize()

        # Execute the cycle using the loaded devices and production context
        prod_cycle(app_ctrl.devices, context=app_ctrl.production_context)
        
    finally:
        # Ensure to cleanly shut down any background thread created by the controller
        app_ctrl.shutdown()

    print("prod_cycle executed successfully.")

