import pandas as pd
import numpy as np


train_df = pd.read_csv("election_discourse.csv")

print(train_df.head())
print()

test_df = pd.read_csv("USElections2024_Source.csv")
print(test_df.head())
print()
