# Gerador de Conteúdo com Python e Gemini API 🤖✨

Este projeto foi desenvolvido como parte do desafio de projeto da DIO: **"Natural ou Fake Natty? Como Vencer na Era das IAs Generativas!"**.

Em vez de apenas gerar um conteúdo estático em um chat online, decidimos criar uma **ferramenta de automação em Python** que consome a API oficial do Google Gemini para produzir conteúdos estruturados e de alta qualidade (e-books, posts e roteiros).

---

## 📒 Descrição do Projeto Gerado
Este repositório contém tanto a ferramenta geradora em Python quanto o conteúdo que foi criado por ela de forma automatizada. 

## 🤖 Tecnologias Utilizadas
- **Python**: Linguagem de programação base para o script de automação.
- **Google Gemini API** (modelo `gemini-2.5-flash`): Utilizado para processamento e geração de conteúdo natural com IA.
- **Google AI Studio**: Plataforma onde criamos a chave de API de forma gratuita.
- **Python-dotenv**: Biblioteca para carregar credenciais sensíveis a partir de um arquivo `.env` de maneira segura.

## 🧐 Processo de Criação
1. **Ambiente e Segurança**: Configuramos um ambiente virtual do Python (`.venv`) e um arquivo `.env` para carregar a chave de acesso da API sem expô-la publicamente no GitHub.
2. **Prompt Engineering (Instruções de Sistema)**: Configuramos personas de redatores profissionais no script Python dependendo do formato escolhido pelo usuário (Artigo, Post ou Roteiro).
3. **Consumo da API**: O script envia o prompt, aguarda o retorno do modelo `gemini-2.5-flash` e gera um arquivo Markdown (.md) formatado de forma automática com o resultado.

## 🚀 Resultados
*   O script gerador de conteúdo em Python: [generate_content.py](file:///C:/Users/nubia/Documents/antigravity/happy-franklin/generate_content.py)
*   **E-book Gerado**: [Introdução às Ferramentas de IA - Do Código ao LLM](file:///C:/Users/nubia/Documents/antigravity/happy-franklin/gerado_introducao_ferramentas_ia_ebook.md)
*   **Roteiro Gerado**: [Roteiro de Podcast/Vídeo - Desmistificando a IA](file:///C:/Users/nubia/Documents/antigravity/happy-franklin/gerado_introducao_ferramentas_ia_roteiro.md)

## 💭 Reflexão
A automação com IAs Generativas mostra como podemos acelerar a criação de conteúdo técnico e de mídia. O grande segredo para o conteúdo parecer o mais humano ("Natty") possível é o uso correto de instruções de sistema (System Instructions) e temperatura, guiando a IA a estruturar o conteúdo com ganchos de leitura reais e tom profissional.
