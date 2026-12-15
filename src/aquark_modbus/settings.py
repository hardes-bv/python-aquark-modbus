"""Settings and configuration from the chlorinator."""

from datetime import time as dt_time

from modbus_connection.model import Component, enum, gauge, integer

from aquark_modbus.const import OperatingMode
from aquark_modbus.fields import time


def _parallel_address(value: int) -> int:
    """Validate the parallel address setting [1..28]."""
    if not 1 <= value <= 28:
        raise ValueError(f"parallel address {value} is outside 1-28")
    return value


def _ideal_orp(value: int) -> int:
    """Validate the ideal ORP setting in mV [650..800]."""
    if not 650 <= value <= 800:
        raise ValueError(f"ideal ORP {value} mV is outside 650-800")
    return value


def _ideal_ph(value: float) -> float:
    """Validate the ideal pH setting [6.50..8.00] (device-verified range)."""
    if not 6.50 <= value <= 8.00:
        raise ValueError(f"ideal pH {value} is outside 6.50-8.00")
    return value


def _pool_volume(value: int) -> int:
    """Validate the pool volume setting in m³ [5..120]."""
    if not 5 <= value <= 120:
        raise ValueError(f"pool volume {value} m³ is outside 5-120")
    return value


def _timer_enable(value: int) -> int:
    """Validate the timer enable setting [0..1]."""
    if not 0 <= value <= 1:
        raise ValueError(f"timer enable {value} is outside 0-1")
    return value


class Settings(Component):
    """Settings and configuration for the chlorinator."""

    register_space = "holding"

    register_ranges = (
        (0, 7),  # Configuration settings
    )

    # 0x0000 (0) - Operating mode [0..3]
    _operating_mode = enum(0, OperatingMode, writable=True)

    # 0x0001 (1) - Parallel address setting [1..28]
    _parallel_address_setting = integer(1, signed=False, writable=_parallel_address)

    # 0x0002 (2) - Ideal ORP setting in mV [650..800]
    _ideal_orp_settings = integer(2, signed=False, unit="mV", writable=_ideal_orp)

    # 0x0003 (3) - Ideal pH setting [650..800], divided by 100
    _ideal_ph_setting = gauge(3, 0.01, signed=False, writable=_ideal_ph)

    # 0x0004 (4) - Pool volume setting in m³ [5..120]
    _pool_volume_settings = integer(4, signed=False, unit="m³", writable=_pool_volume)

    # 0x0005 (5) - Timer enable setting [0..1]
    _timer_enable = integer(5, signed=False, writable=_timer_enable)

    # 0x0006 (6) - Power on time (hour:minute)
    _power_on_time = time(6, writable=True)

    # 0x0007 (7) - Power off time (hour:minute)
    _power_off_time = time(7, writable=True)

    @property
    def operating_mode(self) -> OperatingMode | None:
        """Return the operating mode."""
        return self._operating_mode

    @property
    def parallel_address_setting(self) -> int | None:
        """Return the parallel address setting."""
        return self._parallel_address_setting

    @property
    def ideal_orp_settings(self) -> int | None:
        """Return the ideal ORP setting in millivolts (mV)."""
        return self._ideal_orp_settings

    @property
    def ideal_ph_setting(self) -> float | None:
        """Return the ideal pH setting."""
        return self._ideal_ph_setting

    @property
    def pool_volume_settings(self) -> int | None:
        """Return the pool volume setting in cubic meters (m³)."""
        return self._pool_volume_settings

    @property
    def timer_enable(self) -> int | None:
        """Return the timer enable setting."""
        return self._timer_enable

    @property
    def power_on_time(self) -> dt_time | None:
        """Return the scheduled power-on time."""
        return self._power_on_time

    @property
    def power_off_time(self) -> dt_time | None:
        """Return the scheduled power-off time."""
        return self._power_off_time

    async def async_write_operating_mode(self, mode: OperatingMode) -> None:
        """Set the operating mode."""
        await self.write("_operating_mode", mode)

    async def async_write_parallel_address(self, address: int) -> None:
        """Set the parallel address setting [1..28]."""
        await self.write("_parallel_address_setting", address)

    async def async_write_ideal_orp(self, millivolts: int) -> None:
        """Set the ideal ORP setting in millivolts (mV) [650..800]."""
        await self.write("_ideal_orp_settings", millivolts)

    async def async_write_ideal_ph(self, ph: float) -> None:
        """Set the ideal pH setting [6.50..8.00]."""
        await self.write("_ideal_ph_setting", ph)

    async def async_write_pool_volume(self, cubic_meters: int) -> None:
        """Set the pool volume setting in cubic meters (m³) [5..120]."""
        await self.write("_pool_volume_settings", cubic_meters)

    async def async_write_timer_enable(self, enable: int) -> None:
        """Enable or disable the timer (0 or 1)."""
        await self.write("_timer_enable", enable)

    async def async_write_power_on_time(self, value: dt_time) -> None:
        """Set the scheduled power-on time."""
        await self.write("_power_on_time", value)

    async def async_write_power_off_time(self, value: dt_time) -> None:
        """Set the scheduled power-off time."""
        await self.write("_power_off_time", value)
