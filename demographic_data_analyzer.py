import pandas as pd

def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("Proyecto 2/adult.data.csv")
    print(df.head(10))

    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race = df["race"].value_counts()
    print(race)

    # What is the average age of men?
    average = df[df["sex"] == "Male"]["age"].mean()
    print(average)

    # What is the percentage of people who have a Bachelor's degree?
    porcentaje = len(df[df["education"] == "Bachelors"]) / len(df) * 100
    print(porcentaje)
   
    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?
    porcentaje_50 = df[df["education"].isin(["Bachelors","Masters","Doctorate"])]
    salary = len(porcentaje_50[porcentaje_50["salary"] == ">50K"]) / len(porcentaje_50) * 100

    print(salary)

    # What percentage of people without advanced education make more than 50K?
    C = ["Bachelors","Masters","Doctorate"]
    limpios = df[~df["education"].isin(C)]
    salary_burros = len(limpios[limpios["salary"] == ">50K"]) / len(limpios) * 100
    print(salary_burros)

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    minimo = df["hours-per-week"].min()
    print(minimo)


    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    mini= df[df["hours-per-week"] == minimo]
    salario_huevones = (len(mini[mini["salary"] == ">50K"]) / len(mini)) * 100
    print(salario_huevones)


    # What country has the highest percentage of people that earn >50K?
    porcentajes_por_pais = df.groupby('native-country')['salary'].apply(lambda x: (x == '>50K').mean() * 100)

    pais_top = porcentajes_por_pais.idxmax()
    porcentaje_top = porcentajes_por_pais.max()

    print(pais_top)
 
    # Identify the most popular occupation for those who earn >50K in India.
    
    filtro_india_top = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    ocupacion_popular = filtro_india_top['occupation'].value_counts().idxmax()

    print(ocupacion_popular)


    # DO NOT MODIFY BELOW THIS LINE


calculate_demographic_data()