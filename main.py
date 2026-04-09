from pages.template import Template 
from ve_util import detect
from utilities.gui_util import AppService
import os 


if __name__ == "__main__":
    template = Template()
    template\
        .setup()
    detect\
        .import_pack("PyQt6")\
        .import_pack("colorama")
    app = AppService()
    app.set_central_widget()\
        .set_stack_widget()\
        .start_service()
