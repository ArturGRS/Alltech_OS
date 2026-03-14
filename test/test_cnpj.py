import requests

def test_consultar_cnpj(cnpj):
    url = f"https://api.opencnpj.org/{cnpj}"
    print(f"Testando CNPJ: {cnpj}")
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Resposta JSON:")
            print(response.json())
        else:
            print(f"Erro: {response.text}")
    except Exception as e:
        print(f"Falha na conexão: {e}")

if __name__ == "__main__":
    # CNPJ de exemplo (Google Brasil por exemplo se existir no opencnpj) 
    # ou um CNPJ público conhecido. Usando o do Google Brasil: 06990590000123
    test_consultar_cnpj("06990590000123")
