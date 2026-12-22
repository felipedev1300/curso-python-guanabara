num = int(input('informe um numero: '))
n1 = num // 1 % 10
n2 = num // 10 % 10
n3 = num // 100 % 10
n4 = num // 1000 % 10
print(f'analisando o numero {num}')
print(f'a unidade: {n1}')
print(f'a dezena: {n2} ')
print(f'a centena: {n3} ')
print(f'a milhar: {n4} ')