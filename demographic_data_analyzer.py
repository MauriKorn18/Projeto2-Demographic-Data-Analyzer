import pandas as pd # Importa a biblioteca Pandas para manipulação de dados


def calculate_demographic_data(print_data=True):
    # Lê o arquivo CSV
    df = pd.read_csv("adult.data.csv")

    # 1) Conta quantas pessoas existem em cada raça (retorna uma Series)
    race_count = df["race"].value_counts()

    # 2) Calcula a idade média dos homens (arredonda para 1 casa decimal)
    average_age_men = round(df.loc[df["sex"] == "Male", "age"].mean(), 1)

    # 3) Calcula o percentual de pessoas com educação "Bachelors"
    # (True/False vira 1/0 ao tirar a média; multiplica por 100 para virar %)
    percentage_bachelors = round((df["education"] == "Bachelors").mean() * 100, 1)

    # 4) e 5) Cria máscara para ensino avançado (Bachelors/Masters/Doctorate)
    higher_ed_mask = df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    higher_education = df[higher_ed_mask]    # Separa quem tem ensino avançado
    lower_education = df[~higher_ed_mask]    # Separa quem NÃO tem ensino avançado

    # Percentual de pessoas com ensino avançado que ganham >50K
    higher_education_rich = round(
        (higher_education["salary"] == ">50K").mean() * 100, 1
    )
    # Percentual de pessoas sem ensino avançado que ganham >50K
    lower_education_rich = round(
        (lower_education["salary"] == ">50K").mean() * 100, 1
    )

    # 6) Encontra o mínimo de horas trabalhadas por semana
    min_work_hours = int(df["hours-per-week"].min())

    # 7) Filtra apenas quem trabalha o mínimo de horas
    min_workers = df[df["hours-per-week"] == min_work_hours]
    num_min_workers = len(min_workers)
    # Percentual de pessoas desse grupo que ganham >50K
    rich_percentage = round((min_workers["salary"] == ">50K").mean() * 100, 1)

    # 8) País com maior percentual de pessoas que ganham >50K
    # Contagem total por país
    country_counts = df["native-country"].value_counts()
    # Contagem de >50K por país
    country_rich_counts = df.loc[df["salary"] == ">50K", "native-country"].value_counts()
    # Percentual de ricos por país (divide e multiplica por 100); remove NaN
    country_rich_pct = (country_rich_counts / country_counts * 100).dropna()

    # País com maior percentual
    highest_earning_country = country_rich_pct.idxmax()
    # Valor desse percentual (arredonda 1 casa)
    highest_earning_country_percentage = round(country_rich_pct.max(), 1)

    # 9) Ocupação mais comum entre quem ganha >50K na Índia
    in_rich = df[(df["native-country"] == "India") & (df["salary"] == ">50K")]
    # .mode() retorna a(s) ocupação(ões) mais frequente(s)
    mode_occ = in_rich["occupation"].mode()
    # Pega a primeira ocupação do modo (se existir)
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

    # Retorna um dicionário com todos os resultados (usado pelos testes)
    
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
