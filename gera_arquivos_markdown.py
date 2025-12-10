import os
from datetime import datetime

# Lista de todas as seções do curso
secoes = [
    "01_Primeiros_Passos",
    "02_Fundamentos",
    "03_Praticando_com_o_Python",
    "04_Modulos_Built_in",
    "05_POO",
    "06_Praticando_POO",
    "07_Interface_Grafica_Gradio",
    "08_Topicos_Avancados",
    "09_Integracao_Banco_de_Dados",
    "10_Integracao_com_MongoDB",
    "11_Testes_com_PyTest",
    "12_Desenvolvendo_Aplicacoes_com_Tkinter",
    "13_Flet_Fundamentos",
    "14_Flet_Desenvolvimento_de_Projetos",
    "15_FastAPI_Criando_Dois_Projetos_do_Zero",
    "16_Streamlit_Desenvolvendo_um_Dashboard_Completo",
    "17_Streamlit_Construa_Data_Apps_do_Zero",
    "18_Dash_Construa_Dashboards_Profissionais_com_Python",
    "19_Flask_Desenvolvendo_Aplicacoes",
    "20_Flask_Desenvolva_uma_API_do_Zero_App_Flutter",
    "21_Django_Hands_On",
    "22_Django_URLs_Templates_Models_Forms_e_Mais",
    "23_Django_Rest_Framework_Crie_uma_API_Profissional_do_Zero",
    "24_Django_com_React",
    "25_Numpy",
    "26_Pandas",
    "27_DataViz_Visualizacao_de_Dados",
    "28_Engenharia_de_Prompts",
    "29_Analytics",
    "30_VC_Aplicacoes_em_Visao_Computacional",
    "31_PLN_Aplicacoes_em_Processamento_de_Linguagem_Natural",
    "32_Automacao_de_Tarefas_E-mails_Planilhas_etc",
    "33_Web_Scraping",
    "34_LLMs_Overview",
    "35_A_Jornada_Nomade_Digital",
    "36_BONUS_Seguranca_em_Aplicacoes_Web_com_Kali_Linux"
]


def criar_template_zettelkasten(nome_secao):
    """Cria o conteúdo do template Zettelkasten"""
    data_atual = datetime.now().strftime("%Y-%m-%d")
    hora_atual = datetime.now().strftime("%H:%M")

    # Remove números e underscores para o título
    titulo = nome_secao.split('_', 1)[1].replace('_', ' ') if '_' in nome_secao else nome_secao

    template = f"""---
id: {nome_secao.lower()}
title: {titulo}
tags: [python, curso, programacao]
created: {data_atual}
updated: {data_atual}
---

# {titulo}

**Data de Criação:** {data_atual} {hora_atual}  
**Status:** 🔴 Não iniciado / 🟡 Em progresso / 🟢 Concluído

---

## 📋 Resumo

Breve descrição sobre o que será aprendido nesta seção.

---

## 🎯 Objetivos de Aprendizagem

- [ ] Objetivo 1
- [ ] Objetivo 2
- [ ] Objetivo 3

---

## 📚 Conceitos Principais

### Conceito 1
Descrição do conceito...

### Conceito 2
Descrição do conceito...

---

## 💻 Exemplos de Código

```python
# Exemplo prático
def exemplo():
    pass
```

---

## 🔗 Links Relacionados

- [[conceito_relacionado]]
- [[outra_secao]]

---

## 📝 Notas Adicionais

Observações importantes, dúvidas ou insights...

---

## 🔄 Próximos Passos

- [ ] Tarefa 1
- [ ] Tarefa 2

---

## 📖 Referências

- Documentação oficial
- Artigos relevantes
- Recursos adicionais

"""
    return template


def criar_arquivos():
    """Cria os arquivos .md para todas as seções"""
    pasta_atual = os.getcwd()
    contador = 0

    print("🚀 Iniciando criação dos arquivos Zettelkasten...\n")

    for secao in secoes:
        nome_arquivo = f"{secao}.md"
        caminho_completo = os.path.join(pasta_atual, nome_arquivo)

        # Verifica se o arquivo já existe
        if os.path.exists(caminho_completo):
            print(f"⚠️  Arquivo já existe: {nome_arquivo}")
            continue

        # Cria o arquivo com o template
        try:
            with open(caminho_completo, 'w', encoding='utf-8') as arquivo:
                conteudo = criar_template_zettelkasten(secao)
                arquivo.write(conteudo)

            print(f"✅ Criado: {nome_arquivo}")
            contador += 1
        except Exception as e:
            print(f"❌ Erro ao criar {nome_arquivo}: {str(e)}")

    print(f"\n🎉 Processo concluído! {contador} arquivos criados com sucesso!")
    print(f"📁 Local: {pasta_atual}")


def mover_arquivos_para_pastas():
    """Move os arquivos .md para suas respectivas pastas"""
    pasta_atual = os.getcwd()
    contador = 0
    erros = 0

    print("🚀 Iniciando movimentação dos arquivos...\n")

    for secao in secoes:
        nome_arquivo = f"{secao}.md"
        caminho_arquivo = os.path.join(pasta_atual, nome_arquivo)
        pasta_destino = os.path.join(pasta_atual, secao)
        caminho_destino = os.path.join(pasta_destino, nome_arquivo)

        # Verifica se o arquivo existe
        if not os.path.exists(caminho_arquivo):
            print(f"⚠️  Arquivo não encontrado: {nome_arquivo}")
            continue

        # Verifica se a pasta de destino existe
        if not os.path.exists(pasta_destino):
            print(f"❌ Pasta não existe: {secao}")
            erros += 1
            continue

        # Verifica se já existe arquivo no destino
        if os.path.exists(caminho_destino):
            print(f"⚠️  Arquivo já existe no destino: {secao}/{nome_arquivo}")
            continue

        # Move o arquivo
        try:
            os.rename(caminho_arquivo, caminho_destino)
            print(f"✅ Movido: {nome_arquivo} → {secao}/")
            contador += 1
        except Exception as e:
            print(f"❌ Erro ao mover {nome_arquivo}: {str(e)}")
            erros += 1

    print(f"\n🎉 Processo concluído!")
    print(f"✅ {contador} arquivos movidos com sucesso!")
    if erros > 0:
        print(f"⚠️  {erros} erros encontrados")


if __name__ == "__main__":
    print("=" * 60)
    print("GERADOR DE ARQUIVOS ZETTELKASTEN PARA CURSO DE PYTHON")
    print("=" * 60)
    print()
    print("Escolha uma opção:")
    print("1 - Criar arquivos .md")
    print("2 - Mover arquivos para as pastas")
    print("3 - Criar E mover (tudo de uma vez)")
    print()

    opcao = input("Digite sua opção (1/2/3): ")

    if opcao == "1":
        criar_arquivos()
    elif opcao == "2":
        mover_arquivos_para_pastas()
    elif opcao == "3":
        criar_arquivos()
        print("\n" + "=" * 60 + "\n")
        mover_arquivos_para_pastas()
    else:
        print("\n❌ Opção inválida. Operação cancelada.")