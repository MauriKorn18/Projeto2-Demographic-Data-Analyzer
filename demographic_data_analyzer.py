import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("adult.data.csv")

    # 1) Quantas pessoas de cada raça
    race_count = df["race"].value_counts()

    # 2) Idade média dos homens
    average_age_men = round(df.loc[df["sex"] == "Male", "age"].mean(), 1)

    # 3) % com Bachelor's
    percentage_bachelors = round((df["education"] == "Bachelors").mean() * 100, 1)

    # 4) e 5) % >50K com e sem ensino avançado (Bachelors, Masters, Doctorate)
    higher_ed_mask = df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    higher_education = df[higher_ed_mask]
    lower_education = df[~higher_ed_mask]

    higher_education_rich = round(
        (higher_education["salary"] == ">50K").mean() * 100, 1
    )
    lower_education_rich = round(
        (lower_education["salary"] == ">50K").mean() * 100, 1
    )

    # 6) Mínimo de horas/semana
    min_work_hours = int(df["hours-per-week"].min())

    # 7) % >50K entre quem trabalha o mínimo
    min_workers = df[df["hours-per-week"] == min_work_hours]
    num_min_workers = len(min_workers)
    rich_percentage = round((min_workers["salary"] == ">50K").mean() * 100, 1)

    # 8) País com maior % de >50K
    country_counts = df["native-country"].value_counts()
    country_rich_counts = df.loc[df["salary"] == ">50K", "native-country"].value_counts()
    country_rich_pct = (country_rich_counts / country_counts * 100).dropna()

    highest_earning_country = country_rich_pct.idxmax()
    highest_earning_country_percentage = round(country_rich_pct.max(), 1)

    # 9) Ocupação mais popular entre >50K na Índia
    in_rich = df[(df["native-country"] == "India") & (df["salary"] == ">50K")]
    mode_occ = in_rich["occupation"].mode()
    top_IN_occupation = mode_occ.iloc[0] if not mode_occ.empty else None

    # DO NOT MODIFY BELOW THIS LINE
    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
