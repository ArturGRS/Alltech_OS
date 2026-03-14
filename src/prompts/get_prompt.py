import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_remote_prompt(agent=None, session_state=None, url: str = None) -> str:
    """
    Busca o conteúdo de um prompt de um repositório privado do GitHub utilizando a biblioteca requests.
    Requer GITHUB_TOKEN no ambiente para repositórios privados.
    Compatível com o formato de callable do Agno (recebe agent e session_state).
    """
    if url is None:
        url = "https://raw.githubusercontent.com/Grs-Artur-Inovacao/Prompts-Allconnect/main/SDR/dist/Renata_v2.md"
    
    token = os.getenv("GITHUB_TOKEN")
    headers = {}
    
    if token:
        headers["Authorization"] = f"token {token}"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.text
    except requests.exceptions.HTTPError as e:
        print(f"Erro ao buscar prompt: {e.response.status_code} - {e.response.text}")
        if e.response.status_code == 404:
            print("Verifique se a URL está correta ou se o token tem as permissões necessárias.")
        return ""
    except Exception as e:
        print(f"Erro inesperado: {e}")
        return ""

if __name__ == "__main__":
    # Teste rápido
    prompt = get_remote_prompt()
    if prompt:
        print("Prompt carregado com sucesso!")
        print(prompt[:100] + "...")
    else:
        print("Falha ao carregar o prompt.")
