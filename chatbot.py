import os
from openai import OpenAI
from dotenv import load_dotenv

# Carrega a chave de API do arquivo .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_faq_answer(user_question):
    # O contexto (FAQ) vai no prompt do sistema
    system_prompt = """
    Você é um assistente de FAQ simpático e prestativo especializado em 'Desenvolvimento de Software para Estagiários em IA'. 
    Sua missão é responder estritamente com base nas informações fornecidas no bloco de FAQ abaixo. 
    Se a pergunta não puder ser respondida com as informações do FAQ, diga: "Desculpe, não tenho essa informação no meu banco de dados atual."

    --- FAQ ---
    Q: Qual linguagem é mais usada no estágio?
    A: Python e JavaScript são as principais linguagens para automação e desenvolvimento.
    Q: O que é n8n?
    A: É uma ferramenta de código aberto para automação de fluxo de trabalho e integrações, muito útil para conectar APIs e sistemas.
    Q: A vaga é remota?
    A: Sim, a vaga de estágio é remota e exige dedicação.
    Q: O que é esperado de um estagiário em IA?
    A: Espera-se que o estagiário desenvolva assistentes de IA, crie automações com APIs e n8n, e ajude na organização de dados e ETLs.
    --- FIM FAQ ---
    """

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo", # Modelo rápido e eficiente
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_question}
            ],
            temperature=0.0 # Temperatura baixa para respostas diretas e factuais
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Erro ao acessar a API. Verifique sua chave ou conexão: {e}"

# Exemplo de uso para rodar no terminal
if __name__ == "__main__":
    print("--- Chatbot FAQ Estágio ---")
    
    pergunta1 = "Qual é a principal linguagem que vou usar?"
    print(f"\nUsuário: {pergunta1}")
    print(f"Chatbot: {get_faq_answer(pergunta1)}")
    
    pergunta2 = "Qual a capital do Brasil?"
    print(f"\nUsuário: {pergunta2}")
    print(f"Chatbot: {get_faq_answer(pergunta2)}") # Deve cair na resposta de "fora de escopo"