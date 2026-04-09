import importlib.util
import platform
import os
import subprocess
import sys
from utilities.log_util import Log

class SetUpVenv():
    def __init__(self):
        self.main_data()
        self.pre_check = False

    def main_data(self):
        self.sys = platform.system()
        self.rel = platform.release()
        self.arch = platform.architecture()
        self.os_framework = platform.machine() 
        self.os = f"{self.sys} {self.rel}"
        self.main_data_active = True
        return self
    
    def venv_check(self):
        active = sys.prefix != sys.base_prefix
        if active:
            Log().log_type("INFO").time_stamp().location().message(f"Virtual environment already active")
        else:
            Log().log_type("INFO").time_stamp().location().message(f"Setting up virtual environment")
            subprocess.run([sys.executable, "-m", "venv", ".venv"], check=True)
            if os.path.exists("requirements.txt"):
                subprocess.run([self.python_exec, "-m", "pip", "install", "-r", "requirements.txt"], check= True)
            Log().log_type("INFO").time_stamp().location().message(f"Environment ready at: {self.python_exec}")
        return active
    
    def os_commands(self):
        if self.sys == "Windows":
            self.venv_subdir = "Scripts"
            self.python_bin = "python.exe"
        else:
            self.venv_subdir = "bin"
            self.python_bin = "python"
        if self.check == False:
            self.os_commands()
            self.venv_python = os.path.join(self.venv_subdir, self.python_bin)
            venv_path = os.path.join(os.getcwd(), ".venv")
            self.python_exec = os.path.join(venv_path, self.venv_python)  
            os.execv(self.python_exec, [self.python_exec] + sys.argv)
            return python_exec
        else:
            return sys.executable            
        
    def setup(self):
        if self.pre_check == False:
            self.check = self.venv_check()
            self.pre_check = True
        self.os_commands()
        return self
    
    def import_pack(self, package):
        if importlib.util.find_spec(package):
            Log().log_type("INFO").time_stamp().location().message(f"[{package}] - Package already installed, skipping installation.")
            return self
        exe = getattr(self, 'python_exec', sys.executable)
        command = [exe, "-m", "pip", "install", package]
        try:
            subprocess.run(command, check=True, capture_output=True)
        except Exception as e:
            Log().log_type("ERROR").time_stamp().location().message(f"[ERROR] - Failed to install package '{package}'")
        return self

detect = SetUpVenv()
