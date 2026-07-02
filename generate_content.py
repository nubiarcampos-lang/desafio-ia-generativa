import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Carrega as variáveis de ambiente a partir do arquivo .env
load_dotenv()

# Verifica se a chave de API foi configurada
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "sua_chave_de_api_aqui":
    print("Erro: A variável de ambiente GEMINI_API_KEY não foi configurada no arquivo .env.")
    print("Por favor, crie um arquivo chamado .env com o conteúdo:")
    print("GEMINI_API_KEY=sua_chave_de_api_aqui")
    print("Você pode obter uma chave gratuita em: https://aistudio.google.com/")
    sys.exit(1)

# Inicializa o cliente do Gemini usando a nova biblioteca do Google
client = genai.Client(api_key=api_key)

def generate_content():
    print("=== Gerador de Conteúdo 'Fake Natty' com Gemini API ===")
    
    # Pergunta o tema ao usuário
    topic = input("Digite o tema ou assunto principal do conteúdo: ").strip()
    if not topic:
        print("O tema não pode ser vazio.")
        return
        
    print("\nEscolha o formato do conteúdo:")
    print("1 - E-book / Artigo detalhado")
    print("2 - Post de Blog / LinkedIn")
    print("3 - Roteiro de Podcast / Vídeo")
    format_choice = input("Opção (1-3): ").strip()
    
    if format_choice == "1":
        content_type = "E-book/Artigo"
        system_instruction = (
            "Você é um redator profissional especializado em criar e-books didáticos e atraentes. "
            "Crie um conteúdo rico, com introdução, capítulos ou seções bem detalhadas, exemplos práticos "
            "e uma conclusão. Use markdown para a formatação."
        )
    elif format_choice == "2":
        content_type = "Post"
        system_instruction = (
            "Você é um redator de mídias sociais especializado em posts virais e engajadores para o LinkedIn e Medium. "
            "Crie um post estruturado, com ganchos fortes, bullet points para facilitar a leitura, hashtags relevantes "
            "e um Call to Action (chamada para ação) no final. Use emojis de forma moderada."
        )
    elif format_choice == "3":
        content_type = "Roteiro"
        system_instruction = (
            "Você é um criador de conteúdo de áudio/vídeo e roteirista profissional. "
            "Crie um roteiro dinâmico de podcast ou vídeo curto (YouTube/TikTok), incluindo indicações de fala, "
            "efeitos sonoros (ex: [Efeito: Música de suspense]), tom de voz e pausas. Use markdown."
        )
    else:
        print("Opção inválida.")
        return

    # Prompt enviado à IA
    prompt = f"Crie um {content_type} sobre o seguinte tema: '{topic}'. O conteúdo deve ser de alta qualidade, didático e pronto para publicação."

    print(f"\n[Gerando {content_type} sobre '{topic}' usando Gemini...] (isso pode levar alguns segundos)")
    
    try:
        # Chamada oficial usando o modelo recomendado gemini-2.5-flash
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7,
            )
        )
        
        content = response.text
        
        # Limpa o tema para criar um nome de arquivo válido e amigável
        safe_filename = "".join(c for c in topic if c.isalnum() or c in (" ", "-", "_")).rstrip()
        safe_filename = safe_filename.replace(" ", "_").lower()
        filename = f"gerado_{safe_filename}.md"
        
        # Salva o arquivo gerado
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
            
        print(f"\n🎉 Conteúdo gerado com sucesso!")
        print(f"📁 Salvo em: {filename}")
        print("\nTrecho do conteúdo gerado:")
        print("-" * 40)
        
        # Mostra as primeiras 15 linhas do conteúdo no terminal
        lines = content.splitlines()
        for line in lines[:15]:
            print(line)
        if len(lines) > 15:
            print("...")
        print("-" * 40)
        
    except Exception as e:
        print(f"Ocorreu um erro ao chamar a API do Gemini: {e}")

if __name__ == "__main__":
    generate_content()
