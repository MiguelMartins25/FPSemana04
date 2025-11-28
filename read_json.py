# FPSemana04 #

import json
import os

CAMPOS_OBRIGATORIOS = ["nome", "idade", "localização"]

def ler_json():
    caminho = input().strip()

    try:
        if not os.path.exists(caminho):
            print("Erro: Ficheiro Não Encontrado")
            return

        with open(caminho, "r", encoding="utf-8") as f:
            conteudo = f.read()

        try:
            dados = json.loads(conteudo)
        except json.JSONDecodeError:
            print("Erro: Ficheiro Não Contém JSON Válido")
            return

        if not dados:
            print("Erro: Ficheiro Vazio!")
            return

        campos_faltando = [campo for campo in CAMPOS_OBRIGATORIOS if campo not in dados]
        if campos_faltando:
            print("Erro: Campos Obrigatórios em Falta!")
            return

        print(json.dumps(dados, ensure_ascii=False))

    finally:
        print("Processo Concluído!")


if __name__ == "__main__":
    ler_json()