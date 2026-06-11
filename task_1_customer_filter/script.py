# script by neil -> chro11os

import pandas as pd

df = pd.read_csv("customers.csv")
output = df.to_string()


def checkTotalSpent():
    for total_spent in df["total_spent"]:
        if total_spent >= 100:
            return True
        else:
            return False


def checkLocation():
    for region in df["region"]:
        if region == "North America" or region == "Europe":
            return True
        else:
            return False


def activeState():
    for active in df["active"]:
        if active == True:
            return True
        else:
            return False


def main():
    # if activeState and checkLocation and checkTotalSpent == True:
