import numpy as np
import pandas as pd
print(pd.Series([60,15,42]))
subject = ['nepal','India','China']
period = [23,19,22]
print(pd.Series(data=sales ,
                index=country))






country = ('Nepal','India','China')
jan_sales = [60,15,42]
feb_sales = [23,19,22]
jan_sales(pd.Series(data=sales ,
                index=country))
feb_sales = pd.series(data = feb_sales , 
                      index = country)


print(jan_sales+feb_sales)


number = np.arange(0,6).rshape(3,2)
print(number)
print(pd.Dataframe(numbers,
                   index=["A","B","C"],
                   columns=["X","Y"]))
random_number = np.random.randint(0,50,
                                  size=(5,3))
print(random_number)
df = pd.DataFrame(random_number)
print(df)