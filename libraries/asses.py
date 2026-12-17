import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# # Load dataset
# tips = sns.load_dataset('tips')

# # Convert columns to NumPy arrays
# total_bill = tips['total_bill'].to_numpy()
# tip_np = tips['tip'].to_numpy()

# print("totalbill:", total_bill[:10])
# print("tips:", tip_np[:10])

# # Fill missing values in 'tip' with the median
# median_tip = tips['tip'].median()
# tips['tip'] = tips['tip'].fillna(median_tip)
# print("Median tip:", median_tip)

# # Calculate tip percentage and rank
# tips['tip_percent'] = (tips['tip'] / tips['total_bill']) * 100
# tips['tip_rank'] = tips['tip_percent'].rank(ascending=False)

# # Print the first 5 rows (Fixed 'total_bill' column name)
# print(tips[['total_bill', 'tip', 'tip_percent', 'tip_rank']].head())

# plt.figure(figsize=(8,6))
# plt.scatter(tips['total_bill'],tips['tip'])
# plt.xlabel('total bill')
# plt.ylabel('tip')
# plt.title('bill vs tip')
# plt.grid(True)
# plt.show()



car_crashes = sns.load_dataset('car_crashes')


total_crashes = car_crashes['total'].to_numpy()
print('1. Total crashes NumPy array (first 5):', total_crashes[:5])

alcohol_series = pd.Series(car_crashes['alcohol'], name='alcohol')
print('\n2. Alcohol-related crashes Series (first 5):')
print(alcohol_series.head())


print('\n3. Missing values per column before filling:')
print(car_crashes.isnull().sum())

mean_not_distracted = car_crashes['not_distracted'].mean()
car_crashes['not_distracted'] = car_crashes['not_distracted'].fillna(mean_not_distracted)

print(
    '\nMissing values in not_distracted after filling:',
    car_crashes['not_distracted'].isnull().sum(),
)

