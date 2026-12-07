import pandas as pd
#Get no EEs, no ERs
# Generate data for payroll runs table
# generate er id, er name, tax_ref, sort code, account number
# generate offic id, office name, office address, office city, office post code
# generate EEno, names, dob, address. post code, ni number, jobid,job title, frequency, start date
# generate several years of payslip data

###split payroll data from meta data
class eeNameData():
    """
    Class to process forename and surname data for EEs
    The public method parameter is the number of names required and 
        it returns a tuple containing a list of forenames and a list of surnames
    """
    def __init__(self):
        self.__forenames = self.__get_forenames()
        self.__surnames = self.__get_surnames()

    def __get_surnames(self):
        df = pd.read_html("https://one-name.org/modern-british-surnames/statistics/top-surnames/england-wales/top-500-names/")
        s_surnames = df[0]["Surname"]
        return s_surnames

    def __get_forenames(self):
        #data from https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/livebirths/datasets/babynamesenglandandwalestop100babynameshistoricaldata
        forenames_wrbk = pd.ExcelFile("/home/james/Coding/projects/dummy_payroll_database/docs/RAWDATA_historicalnames2024.xlsx")
        girls_df = forenames_wrbk.parse(sheet_name="Table_1",skiprows=3)
        girls_df = girls_df.drop(columns=["Rank"])
        girls_series = girls_df.stack()
        girls_series = girls_series.reset_index(drop=True)
        boys_df = forenames_wrbk.parse(sheet_name="Table_2",skiprows=3)
        boys_df = boys_df.drop(columns=["Rank"])
        boys_series = boys_df.stack()
        boys_series = boys_series.reset_index(drop=True)
        s_forenames = pd.concat([girls_series,boys_series])
        return s_forenames
    
    def get_ee_name(self):
        return ((self.__forenames.sample(n=1).to_string(index=False).title()),(self.__surnames.sample(n=1).to_string(index=False).title()))

    def get_list_of_names(self, no_ees: int):
        surname_list = []
        forename_list = []
        while no_ees > 0:
            ee_forename,ee_surname = ee_names.get_ee_name()
            forename_list.append(ee_forename)
            surname_list.append(ee_surname)
            no_ees -= 1
        return (forename_list, surname_list)
    
ee_names = eeNameData()
no_ees = 10
forename_list, surname_list = ee_names.get_list_of_names(10)
print(forename_list)
print(surname_list)