# Programa para cálculo de consumo médio de eletrodomésticos em potência Watts e valor a se pago

eletrodoméstico = input("Qual o eletrodoméstico: ")
potência = float(input("Qual a potência do aparelho watts(w): "))
horas_dia = float(input("Horas de uso por dia: "))


#Processamento
consumo_mensal = (potência * horas_dia * 30) / 1000

# Cálculo do custo 
valor_kwh = 0.75
custo_mensal = consumo_mensal * valor_kwh

# Saída formatada
print(f"\nAparelho: {eletrodoméstico}")
print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo_mensal:.2f}")