import inspect
import datetime
from colorama import Fore, Style
import os
os.system('cls' if os.name == 'nt' else 'clear')

class Log():
    def __init__(self):
        self.log = []
        self.log_dict = {
            "DEBUG": Fore.BLUE,
            "INFO": Fore.GREEN,
            "WARNING": Fore.YELLOW,
            "ERROR": Fore.RED,
            "CRITICAL": Fore.MAGENTA
        }

    def log_type(self, type:str):
        self.type = type.upper()
        self.log.append(f"[{self.type}]")
        if self.type in self.log_dict:
            self.color = self.log_dict[self.type]
        else:
            self.color = Fore.WHITE
        return self
    
    def time_stamp(self):
        timestamp = datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
        self.log.append(f"[{timestamp}]")
        return self
    
    def location(self):
        stack = inspect.stack()[2]
        file_name = os.path.basename(stack.filename)
        method_name = stack.function
        self.log.append(f"[{file_name}/{method_name}]")
        return self

    def message(self, text:str):
        self.log.append(text)
        self.unified_log = " ".join(self.log)
        print(f"{self.color}{self.unified_log}{Style.RESET_ALL}")
        self.log = []

