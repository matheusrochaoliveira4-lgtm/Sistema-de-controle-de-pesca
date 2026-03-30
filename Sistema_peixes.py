def processar_resultado_pesca(peso_peixe):
    # Definindo constantes (configurações) para facilitar a manutenção
    LIMITE_PERMITIDO = 50.0
    VALOR_MULTA = 4.0
    VALOR_BONUS = 1.0

    if peso_peixe > LIMITE_PERMITIDO:
        excesso = peso_peixe - LIMITE_PERMITIDO
        # Exemplo: aplicando multa sobre o excesso
        total = excesso * VALOR_MULTA
        return f"Multa aplicada: R$ {total:.2f} (Excesso de {excesso:.2f}kg)"
    else:
        # Pescador dentro do limite, recebe bonificação
        return f"Bonificação recebida: R$ {VALOR_BONUS:.2f}"

def main():
    try:
        peso = float(input("Digite o peso do peixe (kg): "))
        if peso < 0:
            print("Peso inválido.")
            return
            
        resultado = processar_resultado_pesca(peso)
        print("-" * 30)
        print(resultado)
        print("-" * 30)
        
    except ValueError:
        print("Erro: Por favor, digite um valor numérico válido.")

if __name__ == "__main__":
    main()
