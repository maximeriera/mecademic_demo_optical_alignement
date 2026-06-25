import sys
import os
import time

# Ensure mecademic_demo_app is in the Python path for standalone execution
app_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'mecademic_demo_app'))
if app_path not in sys.path:
    sys.path.insert(0, app_path)

from devices import Device
from devices.MecaRobot import MecaRobot
from typing import Dict

def home(devices: Dict[str, Device]):
    """Logic for HOME task."""
    mirror:MecaRobot = devices["mirror_robot"]
    dispenser:MecaRobot = devices["dispenser_robot"]

    JOINT_VEL = 30

    mirror.api.SetJointVel(JOINT_VEL + 10)
    dispenser.api.SetJointVel(JOINT_VEL)

    mirror.api.MoveJoints(-3.53824, 38.97176, 20.74122, -4.09573, -59.77675, 2.0643)
    dispenser.api.MoveJoints(9.83462, -1.54648, 25.02203, -48.45816, 31.12531, 116.25669)

    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()
    
    return

if __name__ == '__main__':
    import os
    import logging
    from core.ApplicationController import ApplicationController

    logging.basicConfig(level=logging.INFO)
    print("Running standalone test for home...")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, "config.yaml")

    # Load actual device configurations
    app_ctrl = ApplicationController(config_path=config_path)

    try:
        # Optional: uncomment to actually communicate with hardware
        app_ctrl.initialize()

        home(app_ctrl.devices)
    finally:
        app_ctrl.shutdown()

    print("Test completed successfully.")
