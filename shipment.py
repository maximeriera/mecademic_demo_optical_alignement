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

def shipment(devices: Dict[str, Device]):
    """Logic for SHIPMENT task."""
    mirror:MecaRobot = devices["mirror_robot"]
    dispenser:MecaRobot = devices["dispenser_robot"]

    JOINT_VEL = 30

    mirror.api.SetJointVel(JOINT_VEL + 10)
    dispenser.api.SetJointVel(JOINT_VEL)

    mirror.api.MoveJoints(0, -60, 60, 90, 0, 0)
    dispenser.api.MoveJoints(0, -60, 60, 90, 0, -45)

    mirror.api.WaitIdle()
    dispenser.api.WaitIdle()
    return

if __name__ == '__main__':
    import os
    import logging
    from core.ApplicationController import ApplicationController

    logging.basicConfig(level=logging.INFO)
    print("Running standalone test for shipment...")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, "config.yaml")

    # Load actual device configurations
    app_ctrl = ApplicationController(config_path=config_path)

    try:
        # Optional: uncomment to actually communicate with hardware
        app_ctrl.initialize()

        shipment(app_ctrl.devices)
    finally:
        app_ctrl.shutdown()

    print("Test completed successfully.")
