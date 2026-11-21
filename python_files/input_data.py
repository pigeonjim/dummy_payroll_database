"""
This module has the functionality for inputing rows
into tables in the database by the end user.
Each input will be checked. Cast if required.
Then INSERT into the database
It has an interface to allow for different input methods
, a data checking class chkData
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
        #path to csv file
        self.__path = path
        self._data = []
    def get_new_data(self, delimiter: str = ","):
        """
        csv must have a header
        Header must be field names
        data will be in the following format -
        a list of dictionaries; one per row
        dictionary is key = field name - value = data"""
        with open(self.__path, 'r') as csv_file:
            self._data = list(csv.DictReader(csv_file,delimiter=delimiter))
    def chk_new_data(self):
        """check new data"""
        #pass list to checking function
    def insert_new_data(self):
        """INSERT data into DB"""

class keyNewData(readNewDataInterface):
    "Get new data from end user via console"
    def __init__(self):
        self._data = []
    def get_new_data(self):
        """
        read in new data via console
        data will be in the following format -
        a list of dictionaries; one per row
        dictionary is key = field name - value = data"""
    def chk_new_data(self):
        """check new data"""
    def insert_new_data(self):
        """INSERT data into DB"""

class qryNewDataSQL(readNewDataInterface):
    """Get new data by querying another database"""
    def __init__(self, db_ob):
        pass
    def get_new_data(self):
        """read in new data"""
    def chk_new_data(self):
        """check new data"""
    def insert_new_data(self):
        """INSERT data into DB"""

class chkData:
    def __init__(self):
        pass

class newDataInputing:
    def __init__(self):
        pass