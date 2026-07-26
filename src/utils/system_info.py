import esp  # type: ignore
import gc
import machine
import os
import sys
from config.config import SYSTEM_INFO_LOG
from src.logger.setup import Logger

class SystemInfo:
    _log: Logger = Logger("SystemInfo")

    @classmethod
    def log(cls) -> None:
        if not SYSTEM_INFO_LOG:
            return

        gc.collect()

        freq_mhz = machine.freq() // 1000000
        platform = sys.platform
        python_ver = ".".join(map(str, sys.implementation.version))

        free_ram = gc.mem_free() / 1024
        used_ram = gc.mem_alloc() / 1024
        total_ram = free_ram + used_ram
        ram_percent = (used_ram / total_ram) * 100 if total_ram > 0 else 0

        flash_size_mb = esp.flash_size() / (1024 * 1024)

        try:
            vfs_stats = os.statvfs('/')
            block_size = vfs_stats[0]
            disk_total_kb = (vfs_stats[2] * block_size) / 1024
            disk_free_kb = (vfs_stats[3] * block_size) / 1024
            disk_used_kb = disk_total_kb - disk_free_kb
            disk_percent = (disk_used_kb / disk_total_kb) * 100 if disk_total_kb > 0 else 0
            disk_str = f"{disk_used_kb:.1f} KB / {disk_total_kb:.1f} KB ({disk_percent:.1f}%) | Free: {disk_free_kb:.1f} KB"
        except Exception:
            disk_str = "N/A"

        try:
            import esp32  # type: ignore
            temp_c = (esp32.raw_temperature() - 32) * 5 / 9
            temp_str = f"{temp_c:.1f}°C"
        except Exception:
            temp_str = "N/A"

        cls._log.debug(f"Platform: {platform} (MicroPython v{python_ver})")
        cls._log.debug(f"CPU Freq: {freq_mhz} MHz | Chip Temp: {temp_str}")
        cls._log.debug(f"Flash Hardware: {flash_size_mb:.1f} MB")
        cls._log.debug(f"Disk (VFS): {disk_str}")
        cls._log.debug(f"RAM Usage: {used_ram:.1f} KB / {total_ram:.1f} KB ({ram_percent:.1f}%) | Free: {free_ram:.1f} KB")