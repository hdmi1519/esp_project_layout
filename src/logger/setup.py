import logging
import time
from config.config import LOG_LEVEL

class Logger:
    _instances: dict[str, "Logger"] = {}
    _logger: logging.Logger
    name: str

    logging.basicConfig(level=LOG_LEVEL, format="%(message)s")

    def __new__(cls, name: str) -> "Logger":
        if name not in cls._instances:
            instance: Logger = super().__new__(cls)
            instance.name = name
            instance._logger = logging.getLogger(name)
            cls._instances[name] = instance

        return cls._instances[name]

    def _fmt(self, level: str, msg: str) -> str:
        seconds = time.ticks_ms() // 1000

        hours = (seconds // 3600) % 24
        minutes = (seconds // 60) % 60
        secs = seconds % 60

        return f"[{hours:02d}:{minutes:02d}:{secs:02d}] [{level}:({self.name})] -> {msg}"

    def debug(self, msg: str) -> None:
        self._logger.debug(self._fmt("DEBUG", msg))

    def info(self, msg: str) -> None:
        self._logger.info(self._fmt("INFO", msg))

    def warning(self, msg: str) -> None:
        self._logger.warning(self._fmt("WARNING", msg))

    def error(self, msg: str) -> None:
        self._logger.error(self._fmt("ERROR", msg))

    @classmethod
    def set_level(cls, level: int) -> None:
        logging.getLogger().setLevel(level)