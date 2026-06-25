from __future__ import annotations

import time
from typing import Dict

from devices import Device


# def inspect_only(devices: Dict[str, Device], context=None):
#     """Example manual runtime action.
#
#     Implement project-specific inspection-only logic here.
#     """
#     time.sleep(1)



def get_manual_actions():
    """Return project-specific manual actions exposed in the Manual tab."""
    return {
        # "inspect_only": inspect_only,
    }
