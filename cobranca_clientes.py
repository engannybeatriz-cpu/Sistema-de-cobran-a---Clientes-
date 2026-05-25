# Sistema de Cobrança de Clientes

clientes = [
    {"nome": "João Silva",   "divida": 1500.00},
    {"nome": "Maria Souza",  "divida": 800.50},
    {"nome": "Carlos Lima",  "divida": 2300.75},
    {"nome": "Ana Pereira",  "divida": 450.00},
]

print("=" * 45)
print("   SISTEMA DE COBRANÇA DE CLIENTES")
print("=" * 45)

for cliente in clientes:
    nome   = cliente["nome"]
    divida = cliente["divida"]
    total_pago = 0.0

    print(f"\nCliente: {nome}")
    print(f"Saldo devedor: R$ {divida:.2f}")
    print("-" * 45)

    while total_pago < divida:
        restante = divida - total_pago
        print(f"  Valor restante: R$ {restante:.2f}")

        parcela = float(input("  Informe o valor da parcela: R$ "))

        if parcela <= 0:
            print("  Valor inválido. Digite um valor maior que zero.")
            continue

        total_pago += parcela

        if total_pago >= divida:
            excedente = total_pago - divida
            print(f"\n  ✅ Dívida de {nome} quitada!")
            if excedente > 0:
                print(f"  Troco/excedente: R$ {excedente:.2f}")
        else:
            print(f"  Parcela registrada. Total pago até agora: R$ {total_pago:.2f}")

print("\n" + "=" * 45)
print("  Todos os clientes foram processados.")
print("=" * 45)
