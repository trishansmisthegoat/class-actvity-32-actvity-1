import pandas as pd 
import numpy as np 
exam_data = {'name' : ['anastasia', 'kevin', 'james', 'verstappen'],
             'score': [12.5, 9, 16.5, np.nan, 9]
             'attempts': [1, 3, 2, 3],
            'qualify': ['yes','no', 'yes', 'no']}
lables = ['a', 'b', 'c', 'd']
df = pd.dataframe(exam_data , index=lables)
print("summary of the basix information about this dataframe and its data:")
print(df.info())