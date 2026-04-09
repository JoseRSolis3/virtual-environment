
class DataHub():
    def __init__(self):
        self.data_library = {}

    def data_entry(self, data_tag, data, update=True):
        try:
            if update:
                status = "UPDATED" if data_tag in self.data_library else "ADDED"
                print(f"[{data_tag}] - {status}")
            self.data_library[data_tag] = data
        except Exception as e:
            print("[ERROR] - {e}")
        print(f"[CURRENT LIBRARY] - {self.data_library}")
        return self
    
    def remove_data(self, data_tag):
        try:
            self.data_library.pop(data_tag)
            print(f"[{data_tag}] - REMOVED")
        except Exception as e:
            print(f"[ERROR] - {e}")
        print(f"[CURRENT LIBRARY] - {self.data_library}")
        return self
    
central_hub = DataHub()
virtual_environment = DataHub()

central_hub.data_entry("test1", True).remove_data("test1")