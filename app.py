import json
import os

ARQUIVO_DADOS = "transacoes.json"

def carregar_transacoes():
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except json.JSONDecodeError:
            return []
    return []

def salvar_transacoes(lista):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, indent=4)

def adicionar_transacao(lista):
    print("\n=== Nova Transação ===")

    descricao = input("Descrição: ")

    while True:
        despOrRec = input("Valor (R$): ")
        try:
            valor = float(despOrRec)
            break
        except ValueError:
            print("Valor inválido. Digite apenas números.")

    while True:
        tipo = input("Tipo (receita/despesa): ").lower()
        if tipo in ("receita", "despesa"):
            break
        print("Tipo inválido. Informe 'receita' ou 'despesa'.")

    nova = {
        "descricao": descricao,
        "valor": valor,
        "tipo": tipo
    }

    lista.append(nova)
    salvar_transacoes(lista)
    print("Transação registrada com sucesso!")

def listar_transacoes(lista):
    print("\n=== Extrato ===")

    if not lista:
        print("Nenhuma transação encontrada.")
        return

    total_receitas = 0
    total_despesas = 0

    for t in lista:
        valor_formatado = f"R$ {t['valor']:.2f}"

        if t["tipo"] == "receita":
            total_receitas += t["valor"]
            print(f"+ {t['descricao']}: {valor_formatado}")
        else:
            total_despesas += t["valor"]
            print(f"- {t['descricao']}: {valor_formatado}")

    saldo = total_receitas - total_despesas

    print("------------------------------")
    print(f"Total de Receitas: R$ {total_receitas:.2f}")
    print(f"Total de Despesas: R$ {total_despesas:.2f}")
    print(f"Saldo Final: R$ {saldo:.2f}")

def main():
    transacoes = carregar_transacoes()

    while True:
        print("\n=== Controle Financeiro ===")
        print("1 - Adicionar transação")
        print("2 - Listar transações")
        print("3 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            adicionar_transacao(transacoes)
        elif opcao == "2":
            listar_transacoes(transacoes)
        elif opcao == "3":
            print("Saindo... Até mais!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()