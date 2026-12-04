from __future__ import annotations

from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.entity import DeviceInfo

from .const import DEVICE_MODEL, MANUFACTURER
from .device import ACInfinityDevice


def build_device_info(device: ACInfinityDevice) -> DeviceInfo:
    """Build the device registry info shared by all entities of a device."""
    version = device.state.version
    return DeviceInfo(
        name=device.name,
        model=DEVICE_MODEL[device.state.type],
        manufacturer=MANUFACTURER,
        sw_version=None if version is None else str(version),
        connections={(dr.CONNECTION_BLUETOOTH, device.address)},
    )
