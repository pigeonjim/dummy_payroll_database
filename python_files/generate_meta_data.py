import pandas as pd, numpy as np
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
        #forenames are taken from 2 excel sheets and combined into a series which is returned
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
    
class addressData():
    def __init__(self):
        self.__streets = self.__get_streets()
        self.__pcode_county_town = self.__get_pcode_county_town()

    def __get_streets(self):
        #street names from https://www.thefactsite.com/most-common-street-names-in-uk/
        return pd.read_csv("/home/james/Coding/projects/dummy_payroll_database/docs/street_names.csv")

    def __get_pcode_county_town(self):
        return pd.read_csv("/home/james/Coding/projects/dummy_payroll_database/docs/post_codes.csv")

    def get_address(self):
        rng = np.random.default_rng(seed=1978)
        s_houseNo = rng.integers(low=1,high=250)
        street = self.__streets["street_name"].sample(n=1).to_string(index=False).title().strip()
        pcde_cnty_town = self.__pcode_county_town.sample(n=1)
        return ((f"{s_houseNo} {street} {pcde_cnty_town["town"].to_string(index=False).title()}"
                f" {pcde_cnty_town["county"].to_string(index=False).title() 
                    if pcde_cnty_town["county"].to_string(index=False).title() != pcde_cnty_town["town"].to_string(index=False).title() 
                    else ""}")
                ,(f"{pcde_cnty_town["post_code"].to_string(index=False)}"))

    def get_list_of_addesses(self, noAdds: int):
        add_list = []
        pcode_list = []
        while noAdds > 0:
            addrs,pcode = self.get_address()
            add_list.append(addrs)
            pcode_list.append(pcode)
            noAdds -= 1
        return (add_list,pcode_list)


ee_names = eeNameData()
no_ees = 10
forename_list, surname_list = ee_names.get_list_of_names(10)
ee_address = addressData()
add_list,pcode_list = ee_address.get_list_of_addesses(30)
print(len(add_list))
print(len(pcode_list))