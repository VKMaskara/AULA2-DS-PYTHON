nome = str(input('Digite seu nome:'))
dia = int(input("Dia de nascimento:"))
mes = int(input("Mês de nascimento:"))
ano = int(input("Ano de nascimento:"))

print(f"Olá {nome}! Prazer em te conhecer.")
print(f'Você nasceu em' f'{dia}', f'{mes}', f'{ano}'' correto!', sep="/")

print(f"Você tem {2025 - ano} anos")