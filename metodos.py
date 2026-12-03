import json # lib para trabalhar com arquivos .json
import os #lib para utilizar funções do sistema operacional 
from datetime import datetime #lib para tratar datas / hora 
from validarCPF import validar_cpf

# constante GLOBAL (pode ser acessado em qualquer ponto do código)
PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, "clientes.json")

def carregar_clientes():
    # Verifica se o caminho para o arquivo existe
    if os.path.exists(ARQUIVO):
        # Abre o arquivo e carrega as informações que existem nele
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo) # devolve a lista de clientes carregada
    return [] # devolve uma lista vazia

def gravar_cliente(cliente):
    # Carregando na variável a lista de clientes que existe no arquivo (se existir)
    listaDeClientes = carregar_clientes()
    # Anexar à lista de clientes os dados do cliente informado como parâmetro
    listaDeClientes.append(cliente)

    #Atualiza os dados do arquivo pré-existente
    with open(ARQUIVO, 'w', encoding="utf-8") as arquivo:
        json.dump(listaDeClientes, arquivo, ensure_ascii=False, indent=2)

    # retorna o leght (tamanho) da lista
    # exemplo: retorna 3 se houver 3 clientes   
    return len(listaDeClientes)

#cadastro de clientes
def cadastrar_cliente():
    # solicitar as informações do cliente
    nome = input("Informe o nome: ")
    cpf = input("Informe o seu CPF: ")
    telefone = input("Informe o telefone: ")
    bairro = input("Informe o bairro: ")
    aceitaPromocoes = input("Quer receber promoções (s/n): ").strip().lower() == "s"

    # Exemplo de CPF Válido: 824.256.667-45
    if validar_cpf(cpf) == None:
        print("CPF Inválido")
        return None
    
    #agrupar os dados do cliente em uma ÚNICA variável
    cliente = {
        "nome": nome,
        "telefone": telefone,
        "bairro": bairro,
        "cpf": validar_cpf(cpf),
        "fonte": "sistema",
        "aceita_promocoes": aceitaPromocoes,
        "cadastrado_em": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    gravar_cliente(cliente)
    # Cria e grava os dados em um arquivo
    #with open("clientes.json", "w", encoding="utf-8") as arquivo:
    #    json.dump(cliente, arquivo, ensure_ascii=False, indent=2)

    # Retornamos uma mensagem de sucesso 
    # e o cliente criado para o código principal
    print(f"O cliente {nome} foi gravado com sucesso")
    return cliente

def listar_clientes():
    listaDeClientes = carregar_clientes()
    for posicao, cliente in enumerate(listaDeClientes, start=1):
        # 1 - João da Silva / 21999999999
        print(f"{posicao} - {cliente['nome']} / {cliente['telefone']}")

def excluir_cliente():
    #Carregar a lista de clientes 
    listaDeClientes = carregar_clientes()
    # Impedir que tente apagar clientes da lista vazia
    if not listaDeClientes:
        print("Nenhum cliente cadastrado")
        return None

    listar_clientes() # Listar os clientes que podem ser apagados
    # Pergunta qual o cliente e verifica se o valor informado é um número.
    indice = input("Informe o numero do cliente que deseja exlcuir: ")
    if not indice.isdigit(): # retorna True se o valor for dígito numérico
        print("Informe apenas números")
    else:
        indice = int(indice) - 1 # a listagem começa em 1, o array em 0 

    clienteApagado = listaDeClientes.pop(indice) #remover o cliente na posição indicada 
    
    #Atualiza os dados do arquivo pré-existente
    with open(ARQUIVO, 'w', encoding="utf-8") as arquivo:
        json.dump(listaDeClientes, arquivo, ensure_ascii=False, indent=2)
    
    print(f"Cliente {clienteApagado['nome']} excluido com sucesso!")
    return True  

import subprocess
import time
def limpa_tela():
    # time.sleep(2) # espera 15 segundos 
    subprocess.run("cls" if os.name=="nt" else "clear", shell=True)  

def busca_cpf(cpf: str):
    cpf_procurado = validar_cpf(cpf)
    # Responde se o CPF for inválido
    if not cpf_procurado: 
        print("CPF Inválido")
        return None

    # Buscar o cliente pelo CPF na lista de clientes
    listaDeClientes = carregar_clientes()
    for cliente in listaDeClientes: 
        if cliente["cpf"] == cpf_procurado: 
            return cliente
    return None 

def atualizar_cliente():
    #Pergunto qual o cliente que deseja atualizar
    cliente = busca_cpf(input("Informe o CPF do cliente que deseja atualizar: "))
   
    #Buscar cliente por CPF
    if cliente == None:
        print("Cliente não encontrado")
        return None
    
    #Carrega a lista de clientes do arquivo clientes.json
    listaDeClientes = carregar_clientes()

    #Solicitar dados atualizados
    print("Pressione ENTER para manter o valor atual")

    #Se o usuário não digitar nada, mantém o valor existente
    nome = input(f"Nome [{cliente['nome']}]: "). strip()
    telefone = input(f"Telefone [{cliente['telefone']}]: "). strip()
    bairro = input(f"Bairro [{cliente['bairro']}]: "). strip()
    promoções = input(f"Quer receber promoções (s/n) [{'s' if cliente['aceita_promoloes'] else 'n'}]: "). strip().lower()

    #KISS - Keep it simple stupid
    if novoNome:
        cliente["nome"] = novoNome

    if novoTelefone:
        cliente["telefone"] = novoTelefone    
    
    if novoBairro:
        cliente["bairro"] = novoBairro
    
    if novasPromooes in ("s", "n"):
        cliente["aceita_promoçoes"] = novasPromoçoes == "s"

    #Localiza o cliente na listaClientes
    indice = -1 #não encontrado
    for i, c in enumerate(listaDeClientes):
        if c["cpf"] == cliente["cpf"]:
            print(f"Cliente encontrado na posição {i+i}")
            indice = i
            break #Sai do loop pois já encontrou o cliente

    # 1. Carregar a lista de clientes
    # 2. Verificar se tem clientes na lista 
    # 3. Buscar cliente por cpf
    # 4. Encontrar a posição do cliente na lista 
    # 5. Sobrescrever os dados do cliente
    return True

def _salvar_lista_clientes(listaDeClientes):
    with open(ARQUIVO, 'w', encoding="utf-8") as arquivo:
        json.dump(listaDeClientes, arquivo, ensure_ascii=False, indent=2)


def adicionar_cliente(nome: str, cpf: str, telefone: str, bairro: str, aceita_promocoes: bool = False, fonte: str = "salão"):
    """Valida CPF, evita duplicidade e grava um novo cliente em clientes.json."""
    cpf_validado = validar_cpf(cpf)
    if cpf_validado is None:
        raise ValueError("CPF inválido segundo a regra de cálculo oficial.")

    listaDeClientes = carregar_clientes()
    if any("".join(c for c in str(item.get("cpf", "")) if c.isdigit()) == cpf_validado for item in listaDeClientes):
        raise ValueError("Já existe um cliente cadastrado com este CPF.")

    cliente = {
        "nome": nome.strip(),
        "telefone": telefone.strip(),
        "bairro": bairro.strip(),
        "cpf": cpf_validado,
        "fonte": (fonte or "salão").strip(),
        "aceita_promocoes": bool(aceita_promocoes),
        "cadastrado_em": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }
    gravar_cliente(cliente)
    return cliente


def atualizar_cliente_dados(cpf: str, dados: dict):
    """Atualiza os campos informados de um cliente identificado pelo CPF."""
    cpf_limpo = "".join(c for c in str(cpf) if c.isdigit())
    listaDeClientes = carregar_clientes()

    for idx, cliente in enumerate(listaDeClientes):
        cpf_atual = "".join(c for c in str(cliente.get("cpf", "")) if c.isdigit())
        if cpf_atual == cpf_limpo:
            for campo in ("nome", "telefone", "bairro", "fonte"):
                if campo in dados and dados[campo] is not None:
                    cliente[campo] = str(dados[campo]).strip()
            if "aceita_promocoes" in dados and dados["aceita_promocoes"] is not None:
                cliente["aceita_promocoes"] = bool(dados["aceita_promocoes"])

            listaDeClientes[idx] = cliente
            _salvar_lista_clientes(listaDeClientes)
            return cliente

    return None


def excluir_cliente_por_cpf(cpf: str):
    """Remove um cliente de clientes.json pelo CPF e devolve o registro removido."""
    cpf_limpo = "".join(c for c in str(cpf) if c.isdigit())
    listaDeClientes = carregar_clientes()

    for idx, cliente in enumerate(listaDeClientes):
        cpf_atual = "".join(c for c in str(cliente.get("cpf", "")) if c.isdigit())
        if cpf_atual == cpf_limpo:
            removido = listaDeClientes.pop(idx)
            _salvar_lista_clientes(listaDeClientes)
            return removido

    return None


if __name__ == "__main__":
    while True:
        # limpa_tela()
        print("========== Escolha uma opção: ======")
        opcao = input("1 - Cadastrar | 2 - Listar | 3 - Excluir | 4 - Atualizar | 0 - Sair : ")
        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            excluir_cliente()
        elif opcao == "4":
            atualizar_cliente()
        elif opcao == "0":
            break
        else:
            print("Opção inválida")