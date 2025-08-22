import demographic_data_analyzer # importa a função que faz os cálculos
from unittest import main # importa o "main" do unittest para rodar os testes

# Chama a função e pede para IMPRIMIR o bloco padrão em inglês (print_data=True)
# Isso mostra os resultados originais do exercício antes das Perguntas E Respostas em PORTUGUÊS
data = demographic_data_analyzer.calculate_demographic_data(print_data=True)

# Perguntas e Respostas 
print("=== Perguntas e Respostas ===\n")

print("1) Quantas pessoas de cada raça existem no dataset?")
print("Resposta:\n", data['race_count'], "\n")

print("2) Qual é a idade média dos homens?")
print(f"Resposta: {data['average_age_men']} anos\n")

print("3) Qual é o percentual de pessoas com diploma de Bacharelado (Bachelor's)?")
print(f"Resposta: {data['percentage_bachelors']}%\n")

print("4) Qual é o percentual de pessoas com ensino avançado (Bacharelado/Mestrado/Doutorado) que ganham >50K?")
print(f"Resposta: {data['higher_education_rich']}%\n")

print("5) Qual é o percentual de pessoas sem ensino avançado que ganham >50K?")
print(f"Resposta: {data['lower_education_rich']}%\n")

print("6) Qual é o número mínimo de horas trabalhadas por semana?")
print(f"Resposta: {data['min_work_hours']} horas/semana\n")

print("7) Entre quem trabalha o mínimo de horas/semana, qual o percentual que ganha >50K?")
print(f"Resposta: {data['rich_percentage']}%\n")

print("8) Qual país tem o maior percentual de pessoas que ganham >50K? Qual é esse percentual?")
print(f"Resposta: {data['highest_earning_country']} — {data['highest_earning_country_percentage']}%\n")

print("9) Qual é a ocupação mais comum entre os que ganham >50K na Índia?")
print(f"Resposta: {data['top_IN_occupation']}\n")

# Roda os testes automaticamente
main(module='test_module', exit=False)
