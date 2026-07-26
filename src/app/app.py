from src.logger.setup import Logger
from src.utils.system_info import SystemInfo

class App:
    def __init__(self) -> None:
        self.log: Logger = Logger("App")

    def run(self) -> None:
        SystemInfo.log()
        self.log.debug("Debug log...")