"""
This module has the functionality for inputing rows
into tables in the database by the end user.
Each input will be checked. Cast if required.
Then INSERT into the database
It has an interface to allow for different input methods
and a controller class newDataInputing
"""
from abc import ABC, abstractmethod
import psycopg ,csv, db_functions

class readNewDataInterface(ABC):
    """interface for geting new data for the db"""
    @abstractmethod
    def get_new_data(self):
        """read in new data"""
    def chk_new_data(self):
        """check new data"""
    def insert_new_data(self):
        """INSERT data into DB"""

class readNewDataCSV(readNewDataInterface):
    """Get new data from CSV"""
    def __init__(self, path: str):
        self.__path = path

    def get_new_data(self):
        pass

class keyNewData(readNewDataInterface):
    def __init__(self):
        self._freq_data = {}
    "Get new data from end user via console"
    def get_new_data(self):
        pass

class qryNewDataSQL(readNewDataInterface):
    """Get new data by querying another database"""
    def __init__(self, db_ob):
        pass
