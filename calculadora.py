# --- 1. FUNÇÕES DE OPERAÇÃO ---

def somar(a, b):
    """Retorna a soma de dois números."""
    return a + b


def subtrair(a, b):
    """Retorna a diferença de dois números."""
    return a - b


def multiplicar(a, b):
    """Retorna o produto de dois números."""
    return a * b


def dividir(a, b):
    """Retorna a divisão de dois números. Lida com divisão por zero."""
    if b == 0:
        # Retorna a string de erro para que o bloco principal possa tratá-la.
        return "Erro! Divisão por zero."
    return a / b


# --- 2. FUNÇÃO PRINCIPAL DA CALCULADORA ---

def calculadora():
    """Gerencia o loop de interação da calculadora."""

    print("================================")
    print(" CALCULADORA BÁSICA EM PYTHON ")
    print("================================")

    # Exibe as opções de operação
    print("Selecione a operação:")
    print("1 - Somar (+)")
    print("2 - Subtrair (-)")
    print("3 - Multiplicar (*)")
    print("4 - Dividir (/)")
    print("5 - Sair")

    while True:
        # Pede a escolha do usuário
        escolha = input("\nEscolha uma opção (1/2/3/4/5): ")

        # Verifica se o usuário quer sair
        if escolha == '5':
            print("👋 A calculadora foi encerrada.")
            break

        # Verifica se a escolha é válida
        if escolha in ('1', '2', '3', '4'):
            try:
                # Pede a entrada dos números. Usamos float para permitir números decimais.
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("⚠️ Entrada inválida. Por favor, digite números.")
                continue  # Volta para o início do loop

            resultado = None  # Inicializa o resultado
            operador = ''  # Inicializa o operador

            # Realiza a operação com base na escolha
            if escolha == '1':
                resultado = somar(num1, num2)
                operador = '+'
            elif escolha == '2':
                resultado = subtrair(num1, num2)
                operador = '-'
            elif escolha == '3':
                resultado = multiplicar(num1, num2)
                operador = '*'
            elif escolha == '4':
                resultado = dividir(num1, num2)
                operador = '/'

            # --- CORREÇÃO APLICADA AQUI: Tratamento do Erro de Divisão por Zero ---

            # Verifica se o resultado é a string de erro
            if isinstance(resultado, str) and "Erro!" in resultado:
                print(f"\nResultado: **{resultado}**")
            else:
                # Se não for erro, exibe a operação completa.
                print(f"\nResultado: {num1} {operador} {num2} = **{resultado}**")

        else:
            print("❌ Opção inválida. Por favor, escolha um número de 1 a 5.")


# --- 3. EXECUÇÃO DO PROGRAMA ---

if __name__ == '__main__':
    calculadora()