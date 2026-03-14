import requests
import sys

def test_is_email(email):
    url = "https://bruzmtvjgtiywvycjzqg.supabase.co/functions/v1/validate-email"
    payload = {"email": email}
    print(f"Testando email: {email}")
    try:
        response = requests.post(url, json=payload)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Resposta JSON:")
            print(response.json())
        else:
            print(f"Erro: {response.text}")
    except Exception as e:
        print(f"Falha na conexão: {e}")

if __name__ == "__main__":
    email_to_test = sys.argv[1] if len(sys.argv) > 1 else "teste@google.com"
    test_is_email(email_to_test)
