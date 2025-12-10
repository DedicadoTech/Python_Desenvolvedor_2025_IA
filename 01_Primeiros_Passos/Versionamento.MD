---
id: 02_fundamentos
title: Fundamentos
tags: [python, curso, programacao]
created: 2025-12-10
updated: 2025-12-10
---

# Fundamentos

**Data de Criação:** 2025-12-10 14:36  
**Status:** / 🟢 Concluído

#git
---

## 📋 Resumo

Principais comandos Git e como funciona um sistema de versionamento

---

## 🎯 Objetivos de Aprendizagem

- [ ] Aprender os conceitos do git
- [ ] Aprender comandos do hit
- [ ] Diferenças entre Git e Github

---

## 📚 Conceitos Principais
O git foi criado com o objetivo de gerenciar de forma eficaz versões de um arquivo/código


---

## O que ele faz?
- Cria um Histórico completo de todas as versões dos arquivos
- Tem a capacidade de voltar para qualquer versão anterior
- pode se criar Ramificações (linhas do tempo alternativas) onde você pode testar ideias diferentes
- uma forma de várias pessoas editarem o mesmo arquivo sem bagunçar o trabalho uma das outras
---
## Por que usar?
- Salva seu trabalho: não perca mais código por acidente
- Experimentação Segura: Teste Novas idéias sem medo de quebrar o que já funciona
- Trabalho em equipe:Varias pessoas podem trabalhar no mesmo projeto simultaneamente
- Histórico completo: O que mudo e quando mudou
---

## 💻 Exemplos de Código

```shell
# Configuração
git config --global user.name "seu_nome"
git config --global user.email "email"
```
## comandos usuais
### Inciando um novo repositório git
Cria uma subpasta que contém todos os arquivos necessários para rastrar o gistório de alterações
```shell
git init
```
### Adicionando arquivos ao Staging área

add arquivos ao Staging
```shell
git add nome_do_arquivo.ext
```
add todos os arquivos ao Staging
```shell
git add .
```
Adiciona o diretório
```shell
git add meu_diretorio
```
---
### Salvando as mudanças na linha do tempo do repositório
comittar um arquivo
```shell
git commit meu arquivo.txt
```
comitar vários arquivos
```shell
git commit meu_arquivo.txt meu_outr_arquivo.txt
```
### sincronia o repositório local com o bando de dados remoto (github)
Baixa contéudo de um repositório remoto
```shell
git pull origin nome_da_branch
```

### Cria uma cópia do repositório remoto na máquina local
```shell
git clone URL_do_Repositório
```

### informações sobre o estado atual do repositório
```shell
git status
```
### remover arquivos do diretório atual e do índice (staging)

```shell
git rm nome do arquivo
```
### Salvar mudanças que ainda não foram comitadas
```shell
git stash
```
## 🔗 Links Relacionados

- [[git]]
- [[outra_secao]]

---

## 📝 Notas Adicionais

Observações importantes, dúvidas ou insights...

---

## 🔄 Próximos Passos

- [ ] Criar ReadME para este projeto
- [ ] Subir arquivos para o Github

---

## 📖 Referências

- [Documentação oficial git](https://git-scm.com/docs/git/pt_BR)
- [LocalWEB](https://www.locaweb.com.br/ajuda/wiki/comandos-git/)
- Recursos adicionais

