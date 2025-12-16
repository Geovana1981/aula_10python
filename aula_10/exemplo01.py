def calcula_atendimento(v,  m):
    r = v / m
    return r * 100

for num in  range(1, 4):
    try:
        venda = float(input("Informe o valor da venda: "))
        meta = float(input("Informe a meta: "))
        resultado = calcula_atendimento(venda, meta)
    except ValueError:
        print("\nErro!! Digite apenas números")
    except ZeroDivisionError:
        print("\nErro!! A meta não pode ser zero")
    else:
        print(f"Resultado: {resultado}%")
    finally:
        print("Operação finalizada!")

