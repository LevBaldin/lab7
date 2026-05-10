import pandas as pd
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

df_str_date = df.copy()
df_str_date['Дата народження'] = df_str_date['Дата народження'].dt.strftime('%Y-%m-%d')
df_str_date.insert(0, '№', range(1, len(df_str_date) + 1))

younger_18 = df_str_date[df_str_date['Вік'] < 18]
age_18_45 = df_str_date[(df_str_date['Вік'] >= 18) & (df_str_date['Вік'] <= 45)]
age_45_70 = df_str_date[(df_str_date['Вік'] > 45) & (df_str_date['Вік'] <= 70)]
older_70 = df_str_date[df_str_date['Вік'] > 70]

cols_to_keep = ['№', 'Прізвище', 'Ім’я', 'По батькові', 'Дата народження', 'Вік']

try:
    with pd.ExcelWriter('employees.xlsx') as writer:
        df_str_date.drop(columns=['№', 'Вік']).to_excel(writer, sheet_name='all', index=False)
        younger_18[cols_to_keep].to_excel(writer, sheet_name='younger_18', index=False)
        age_18_45[cols_to_keep].to_excel(writer, sheet_name='18-45', index=False)
        age_45_70[cols_to_keep].to_excel(writer, sheet_name='45-70', index=False)
        older_70[cols_to_keep].to_excel(writer, sheet_name='older_70', index=False)
    print("Ok")
except Exception:
    print("Повідомлення про неможливість створення XLSX файлу.")