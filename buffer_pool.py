from disk_manager import Diskmanager
import os 
class BPM:
    _disk_manager=Diskmanager()
    is_dirty=False
    page=None
    ds={
        "table" : {},
        "row":{}
    }
    def __init__(self,database):
        database_list=os.listdir('database_list')
        is_found=database+".pkl" in database_list
        if is_found:
            self.page=self._disk_manager.read(database)
        else:
            self._disk_manager.write(
                database,
                self._ds
            )
            self.page=self.ds
            self.database=database
        def paging(self):
            if self.is_dirty:
                self._disk_manager.write(self.database,self._page)
                self.is_dirty=False
            return self._page
        def select_rows(self, sql_parser):
            pass
        def insert_row(self, sql_parser):  
            pass
        def create_table(self, sql_parser):  
            pass
