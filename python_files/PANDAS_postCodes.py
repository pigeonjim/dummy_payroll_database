import pandas as pd
####Data for england and wales####
#this data is from https://open-geography-portalx-ons.hub.arcgis.com/datasets/295e076b89b542e497e05632706ab429/about 
op_df = pd.read_csv("/home/james/Downloads/postcodeData/ONSPD_AUG_2025/Data/ONSPD_AUG_2025_UK.csv",usecols=["pcd8", "cty25cd", "bua24cd", "doterm","lad25cd","parncp25cd"])
#Filter out any out of date postcode
op_df = op_df[op_df["doterm"].isna()]
op_df = op_df[~op_df["lad25cd"].isna()]
#filter out data for Northern Ireland, Channel Islands and Isle of Man
op_df = op_df[~op_df["cty25cd"].isin(["N99999999","M99999999","L99999999"])]
#reduce sample size and set a seed to produce consistant results for testing
op_df = op_df.sample(n=50000, random_state=1978)
#adjust formatting in pcd8 to allign with scottish data set - change double spacing to single
op_df["pcd8"] = op_df["pcd8"].str.replace("  "," ")
#load files need to map codes to data
area_list = pd.read_csv("/home/james/Downloads/postcodeData/ONSPD_AUG_2025/Documents/BUA Built Up Area names and codes EW as at 04_24.csv")
county_list = pd.read_csv("/home/james/Downloads/postcodeData/ONSPD_AUG_2025/Documents/CTY County names and codes UK as at 05_25.csv")
#merge area and county
op_df = op_df.merge(county_list[["CTY25CD", "CTY25NM"]]
    , left_on="cty25cd", right_on="CTY25CD"
    , how="left", validate="m:1"
)
op_df = op_df.merge(area_list[["BUA24CD", "BUA24NM"]]
    , left_on="bua24cd", right_on="BUA24CD"
    , how="left", validate="m:m"
)
#LAD data for county pseudos
auth_list = pd.read_csv("/home/james/Downloads/postcodeData/ONSPD_AUG_2025/Documents/LAD Local Authority District names and codes UK as at 04_25.csv")
op_df = op_df.merge(auth_list[["LAD25CD", "LAD25NM"]]
    , left_on="lad25cd", right_on="LAD25CD"
    , how="left", validate="m:1"
)
#Parish data for town NaN
town_list = pd.read_csv("/home/james/Downloads/postcodeData/ONSPD_AUG_2025/Documents/PARNCP Parish_Non_Civil Parish names and codes ew as at 04_25 v2.csv")
op_df = op_df.merge(town_list[["PARNCP25CD", "PARNCP25NM"]]
    , left_on="parncp25cd", right_on="PARNCP25CD"
    , how="left", validate="m:1"
)
####data for scotland####
#scottish post codes from https://www.nrscotland.gov.uk/publications/scottish-postcode-directory-2025/
#load and filter out no longer in use
scots_postcodes = pd.read_csv("/home/james/Downloads/scottishPostCodes/spd_postcodeindex_cut_25_1_csv/SmallUser.csv", usecols=["Postcode","DateOfDeletion","CouncilArea2019Code","Settlement2022Code","CivilParish1930Code"])
scots_postcodes = scots_postcodes[scots_postcodes["DateOfDeletion"].isna()]
#Council data for county
scot_council = pd.read_csv("/home/james/Downloads/scottishPostCodes/spd_geographylookups_25_1_csv/Council Area 2019 Lookup.csv", usecols=["CouncilArea2019Code","CouncilArea2019Name"])
scots_postcodes = scots_postcodes.merge(scot_council[["CouncilArea2019Code","CouncilArea2019Name"]]
                        , left_on="CouncilArea2019Code",right_on="CouncilArea2019Code"
                        , how="left", validate="m:1")
#civil parish for town
scots_parish = pd.read_csv("/home/james/Downloads/scottishPostCodes/spd_geographylookups_25_1_csv/Civil Parish 1930 Lookup.csv", usecols=["CivilParish1930Code","CivilParish1930Name"])
scots_postcodes = scots_postcodes.merge(scots_parish[["CivilParish1930Code","CivilParish1930Name"]]
                        , left_on="CivilParish1930Code",right_on="CivilParish1930Code"
                        , how="left", validate="m:1")
####Join the the data for england, scotland and wales
op_df = op_df.merge(
    scots_postcodes[["Postcode","CouncilArea2019Name","CivilParish1930Name"]],
    left_on="pcd8", right_on="Postcode", how="left"
)
#remane the columns to keep
op_df = op_df.rename(columns={"pcd8":"post_code","CTY25NM" : "county", "BUA24NM" : "town"})
#Replace ONS pseudo and NaN values
mask = op_df["CTY25CD"] == "S99999999"
op_df.loc[mask, "county"] = op_df.loc[mask, "CouncilArea2019Name"]
op_df.loc[mask, "town"] = op_df.loc[mask, "CivilParish1930Name"]
mask = op_df["CTY25CD"].str.endswith("99999999", na=False)
op_df.loc[mask, "county"] = op_df.loc[mask, "LAD25NM"]
mask = op_df["town"].isna()
op_df.loc[mask, "town"] = op_df.loc[mask, "PARNCP25NM"]
#drop the key columns
op_df = op_df.drop(columns=["CTY25CD", "cty25cd","BUA24CD", "bua24cd","doterm","Postcode","CouncilArea2019Name","CivilParish1930Name","PARNCP25CD", "PARNCP25NM","lad25cd","parncp25cd","LAD25CD", "LAD25NM"])
op_df.to_csv("/home/james/Coding/projects/post_codes.csv",index=False)