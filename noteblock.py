import os

ARQUIVO_NOTAS = "notas.txt"

def carregar_notas():
    """Carrega as notas do arquivo, retornando uma lista."""
    if not os.path.exists(ARQUIVO_NOTAS):
        return []
    with open(ARQUIVO_NOTAS, "r", encoding="utf-8") as f:
        return [linha.strip() for linha in f.readlines()]

def salvar_notas(notas):
    """Salva a lista de notas no arquivo."""
    with open(ARQUIVO_NOTAS, "w", encoding="utf-8") as f:
        for nota in notas:
            f.write(nota + "\n")

def listar_notas():
    notas = carregar_notas()
    if not notas:
        print("\n📭 Nenhuma nota encontrada.")
        return
    print("\n📒 Suas notas:")
    for i, nota in enumerate(notas, start=1):
        print(f"{i}. {nota}")

def criar_nota():
    nota = input("\n✏️ Digite sua nova nota: ").strip()
    if nota:
        notas = carregar_notas()
        notas.append(nota)
        salvar_notas(notas)
        print("✅ Nota adicionada!")
    else:
        print("⚠️ Nota vazia não foi salva.")

def editar_nota():
    notas = carregar_notas()
    if not notas:
        print("\n📭 Nenhuma nota para editar.")
        return
    listar_notas()
    try:
        indice = int(input("\nQual nota deseja editar? ")) - 1
        if 0 <= indice < len(notas):
            nova_nota = input("✏️ Digite a nova versão da nota: ").strip()
            if nova_nota:
                notas[indice] = nova_nota
                salvar_notas(notas)
                print("✅ Nota atualizada!")
            else:
                print("⚠️ Nota vazia não foi salva.")
        else:
            print("⚠️ Número inválido.")
    except ValueError:
        print("⚠️ Entrada inválida.")

def excluir_nota():
    notas = carregar_notas()
    if not notas:
        print("\n📭 Nenhuma nota para excluir.")
        return
    listar_notas()
    try:
        indice = int(input("\nQual nota deseja excluir? ")) - 1
        if 0 <= indice < len(notas):
            removida = notas.pop(indice)
            salvar_notas(notas)
            print(f"🗑️ Nota '{removida}' removida!")
        else:
            print("⚠️ Número inválido.")
    except ValueError:
        print("⚠️ Entrada inválida.")

def main():
    while True:
        print("\n=== 📝 Bloco de Notas ===")
        print("1. Listar notas")
        print("2. Criar nova nota")
        print("3. Editar nota")
        print("4. Excluir nota")
        print("0. Sair")

        escolha = input("Escolha uma opção: ")
        if escolha == "1":
            listar_notas()
        elif escolha == "2":
            criar_nota()
        elif escolha == "3":
            editar_nota()
        elif escolha == "4":
            excluir_nota()
        elif escolha == "0":
            print("Até mais! 👋")
            break
        else:
            print("⚠️ Opção inválida!")

if __name__ == "__main__":
    main()