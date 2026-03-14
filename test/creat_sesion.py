import requests
import json

BASE_URL = "http://127.0.0.1:7777"
AGENT_ID = "edson_v2"

def create_session(maquinario_nome):
    """
    Passo 1: Cria a sessão e injeta o contexto no session_state.
    """
    url = f"{BASE_URL}/sessions?type=agent"
    payload = {
        "session_state": {
            "maquinario": maquinario_nome
        },
        "agent_id": AGENT_ID,
        "session_name": f"Conversa sobre {maquinario_nome}"
    }
    
    print(f"\n[1] Criando sessão para: {maquinario_nome}...")
    response = requests.post(url, json=payload)
    
    if response.status_code == 201:
        data = response.json()
        session_id = data.get("session_id")
        print(f"✅ Sessão criada! ID: {session_id}")
        return session_id
    else:
        print(f"❌ Erro ao criar sessão: {response.status_code}")
        print(response.text)
        return None

def send_message(session_id, message, stream=False):
    """
    Passo 2: Envia a mensagem usando o session_id gerado.
    Note que este endpoint usa multipart/form-data.
    """
    url = f"{BASE_URL}/agents/{AGENT_ID}/runs"
    
    # O AgentOS espera multipart/form-data para o endpoint de runs
    data = {
        "message": message,
        "session_id": session_id,
        "stream": str(stream).lower()
    }
    
    print(f"\n[2] Enviando mensagem: '{message}'...")
    
    if stream:
        # Exemplo de leitura de stream (SSE) com requests
        response = requests.post(url, data=data, stream=True)
        for line in response.iter_lines():
            if line:
                decoded_line = line.decode('utf-8')
                if decoded_line.startswith("data: "):
                    try:
                        content = json.loads(decoded_line[6:])
                        if "content" in content:
                            print(content["content"], end="", flush=True)
                    except:
                        pass
        print("\n")
    else:
        response = requests.post(url, data=data)
        if response.status_code == 200:
            res_data = response.json()
            print("🤖 Resposta do Edson:")
            print(res_data.get("content"))
        else:
            print(f"❌ Erro na requisição: {response.status_code}")
            print(response.text)

if __name__ == "__main__":
    # Exemplo de uso:
    #session_id = create_session("Colheitadeira CASE 9250")
    
    # Usando o ID que você já tem ou o gerado acima
    send_message("368bd52e-a73e-4414-bf36-0316a78085e1", "O que eu acabei de perguntar?")
