import pandas as pd
import matplotlib.pyplot as plt
import datetime
import sys

try:
    df = pd.read_csv('employees.csv')
except FileNotFoundError:
    print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    sys.exit()

df['Дата народження'] = pd.to_datetime(df['Дата народження'])
today = pd.to_datetime(datetime.date.today())
df['Вік'] = df['Дата народження'].apply(lambda x: today.year - x.year - ((today.month, today.day) < (x.month, x.day)))

def get_category(age):
    if age < 18: return 'younger_18'
    if 18 <= age <= 45: return '18-45'
    if 45 < age <= 70: return '45-70'
    return 'older_70'

df['Вікова категорія'] = df['Вік'].apply(get_category)

gender_counts = df['Стать'].value_counts()
print("Кількість співробітників за статтю:")
print(gender_counts.to_string())

age_counts = df['Вікова категорія'].value_counts()
print("\nКількість співробітників за віковими категоріями:")
print(age_counts.to_string())

gender_age_counts = df.groupby(['Вікова категорія', 'Стать']).size().unstack(fill_value=0)
print("\nКількість співробітників за статтю та віковими категоріями:")
print(gender_age_counts.to_string())

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

gender_counts.plot(kind='bar', ax=axes[0], color=['blue', 'pink'])
axes[0].set_title('Стать')

age_counts.plot(kind='bar', ax=axes[1], color='orange')
axes[1].set_title('Вікові категорії')

gender_age_counts.plot(kind='bar', ax=axes[2], color=['pink', 'blue'])
axes[2].set_title('Стать за віком')

plt.tight_layout()
plt.show()

print("Ok")