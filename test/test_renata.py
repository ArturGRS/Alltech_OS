import requests
import json
import time

BASE_URL = "http://127.0.0.1:7777"
AGENT_ID = "renata_v3"

def create_session():
    """
    Cria uma nova sessão para o agente Renata.
    """
    url = f"{BASE_URL}/sessions?type=agent"
    payload = {
        "agent_id": AGENT_ID,
        "session_name": f"Teste Renata - {time.strftime('%H:%M:%S')}",
        "session_state": {}
    }
    
    print(f"\n[1] Criando sessão para Renata...")
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        session_id = data.get("session_id")
        print(f"✅ Sessão criada! ID: {session_id}")
        return session_id
    except Exception as e:
        print(f"❌ Erro ao criar sessão: {e}")
        if hasattr(e, 'response') and e.response:
            print(e.response.text)
        return None

def send_message(session_id, message):
    """
    Envia uma mensagem para a sessão criada.
    """
    url = f"{BASE_URL}/agents/{AGENT_ID}/runs"
    
    data = {
        "message": message,
        "session_id": session_id,
        "stream": "false"
    }
    
    print(f"\n[2] Enviando mensagem: '{message}'...")
    try:
        response = requests.post(url, data=data)
        response.raise_for_status()
        res_data = response.json()
        print("🤖 Resposta da Renata:")
        print(res_data.get("content"))
    except Exception as e:
        print(f"❌ Erro ao enviar mensagem: {e}")
        if hasattr(e, 'response') and e.response:
            print(e.response.text)

if __name__ == "__main__":
    # 1. Criar Sessão
    sid = create_session()
    
    if sid:
        # 2. Primeira Chamada
        send_message(sid, "Olá Renata, quero comprar uma máquina")
        send_message(sid, "Quais centro de usinagem vc tem? quero todas")
        send_message(sid, "Esse é meu cnpj 06990590000123")
        send_message(sid, "Esse é meu email areagx@gmail.com")
        send_message(sid, "Artur gemaque, quero comprar uma OKM 855")