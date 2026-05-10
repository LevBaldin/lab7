import csv
import random
import datetime
from faker import Faker

fake = Faker(locale='uk_UA')

male_middles = ["Олександрович", "Дмитрович", "Іванович", "Васильович", "Миколайович", "Петрович", "Володимирович", "Михайлович", "Андрійович", "Сергійович", "Вікторович", "Олексійович", "Юрійович", "Анатолійович", "Богданович", "Тарасович", "Григорович", "Степанович", "Євгенович", "Романович"]
female_middles = ["Олександрівна", "Дмитрівна", "Іванівна", "Василівна", "Миколаївна", "Петрівна", "Володимирівна", "Михайлівна", "Андріївна", "Сергіївна", "Вікторівна", "Олексіївна", "Юріївна", "Анатоліївна", "Богданівна", "Тарасівна", "Григорівна", "Степанівна", "Євгенівна", "Романівна"]

records = []
start_date = datetime.date(1946, 1, 1)
end_date = datetime.date(2011, 12, 31)

for _ in range(300):
    bd = fake.date_between_dates(date_start=start_date, date_end=end_date)
    records.append([
        fake.last_name_male(),
        fake.first_name_male(),
        random.choice(male_middles),
        "Чоловіча",
        bd.strftime("%Y-%m-%d"),
        fake.job(),
        fake.city(),
        fake.address().replace('\n', ' '),
        fake.phone_number(),
        fake.email()
    ])

for _ in range(200):
    bd = fake.date_between_dates(date_start=start_date, date_end=end_date)
    records.append([
        fake.last_name_female(),
        fake.first_name_female(),
        random.choice(female_middles),
        "Жіноча",
        bd.strftime("%Y-%m-%d"),
        fake.job(),
        fake.city(),
        fake.address().replace('\n', ' '),
        fake.phone_number(),
        fake.email()
    ])

random.shuffle(records)

with open('employees.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Прізвище', 'Ім’я', 'По батькові', 'Стать', 'Дата народження', 'Посада', 'Місто проживання', 'Адреса проживання', 'Телефон', 'Email'])
    for r in records:
        writer.writerow(r)