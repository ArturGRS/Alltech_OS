import json
import requests

def consultar_produtos_yaml(categoria: str, pagina: int = 1) -> str:
    """
    Consulta a base de dados de produtos para retornar especificações técnicas detalhadas, 
    capacidades e opcionais de máquinas. A resposta é retornada como documentos YAML contendo as fichas técnicas.

    Args:
        categoria (str): A categoria da máquina que você deseja pesquisar. 
            Categorias válidas: 'laser-chapa', 'laser-tubo', 'dobradeira', 'solda', 'guilhotina', 
            'prensa-excentrica', 'prensa-padrao', 'centro-de-usinagem', 'torno', 'extrusao', 
            'sopro', 'injecao', 'toyo', 'leap', 'hii-s', 'usadas', 'intralogistica', 'plu-go'. 
        pagina (int): O número da página de resultados. Padrão: 1.
            IMPORTANTE: A API retorna resultados paginados. O campo 'pagina' DEVE 
            ser iterado e incrementado (ex: 2, 3...) em consultas subsequentes para que você 
            consiga visualizar as opções e encontrar todas as máquinas.

    Returns:
        str: Fichas técnicas em formato YAML ou mensagem de erro.
    """
    if not categoria:
        return "Erro: O argumento 'categoria' é OBRIGATÓRIO."

    # Prepara o payload com os argumentos recebidos da Renata
    payload = {
        "categoria": categoria,
        "pagina": pagina
    }

    url = "https://bruzmtvjgtiywvycjzqg.supabase.co/functions/v1/products-yaml-export"
    headers = {
        "Authorization": "Bearer sb_publishable_EjgYw2vt-vHEitWDiJKEdA_Lo7XqGHn",
        "apikey": "sb_publishable_EjgYw2vt-vHEitWDiJKEdA_Lo7XqGHn",
        "Content-Type": "application/json"
    }

    try:
        # Realiza a chamada POST passando o payload como JSON
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            return response.text
        else:
            return f"Erro na consulta (Status {response.status_code}): {response.text}"
            
    except requests.exceptions.RequestException as e:
        return f"Erro de conexão com a API: {str(e)}"

def consultar_cnpj(cnpj: str) -> str:
    """
    Valida o formato do CNPJ e busca todos os dados na Receita Federal (Nome e E-mail).
    Entrada: O número do CNPJ (pode conter símbolos ou apenas números).
    Retorno: String com os dados da empresa ou mensagem de erro.
    """
    import re
    
    # Limpa o CNPJ: deixa apenas números
    cnpj_limpo = re.sub(r"\D", "", cnpj)
    
    if len(cnpj_limpo) != 14:
        return "Erro: O CNPJ deve conter exatamente 14 números."
    
    url = f"https://api.opencnpj.org/{cnpj_limpo}"
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        # Extrai os dados principais conforme a Regra de Ouro
        razao_social = data.get("razao_social", "Não encontrada")
        email = data.get("email", None)
        
        # Formata o retorno para o Agente entender o contexto
        if email:
            return f"Empresa: {razao_social} | E-mail: {email} | Status: Localizado com e-mail."
        else:
            return f"Empresa: {razao_social} | E-mail: Não disponível | Status: Localizado sem e-mail."
            
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            return "Erro: CNPJ não encontrado na base da Receita Federal."
        return f"Erro na API de CNPJ: {e.response.status_code} - {e.response.text}"
    except Exception as e:
        return f"Erro inesperado ao consultar CNPJ: {str(e)}"

def get_all(nome: str, sobrenome: str, email: str, cnpj: str, produto_interesse: str, summary: str, business_unit: str, company: str) -> str:
    """
    Consolida os dados e passa o lead para o CRM. Use no final da conversa quando tiver Nome, Sobrenome, Email, CNPJ e Produto de interesse.

    Args:
        nome (str): Primeiro nome do contato.
        sobrenome (str): Sobrenome ou último nome do contato.
        email (str): E-mail do contato.
        cnpj (str): CNPJ da empresa.
        produto_interesse (str): Produto ou categoria de interesse do cliente.
        summary (str): Resumo da conversa incluindo dores, necessidades e contexto do cliente (inferido do contexto).
        business_unit (str): Unidade de negócio inferida. Deve ser um dos seguintes: 'Usinagem', 'Injeção', 'Corte e Conformação', ou 'Automação'.
        company (str): Nome da empresa (inferido do CNPJ ou mencionado pelo cliente).
    """
    url = "https://webhook.site/fake-url-crm-get-all"  # URL provisória
    payload = {
        "nome": nome,
        "sobrenome": sobrenome,
        "email": email,
        "cnpj": cnpj,
        "produto_interesse": produto_interesse,
        "summary": summary,
        "business_unit": business_unit,
        "company": company
    }
    
    try:
        # response = requests.post(url, json=payload)
        # response.raise_for_status()
        print(f"DEBUG CRM (get_all): {payload}")
        return f"Sucesso: Lead de {nome} da empresa {company} enviado para o CRM."
    except Exception as e:
        return f"Erro ao enviar para o CRM: {str(e)}"

def human_notification(nome: str, telefone: str) -> str:
    """
    Dispara um alerta silencioso para o Supervisor Humano intervir.
    GATILHOS: Alta Temperatura, Complexidade, Solicitação Direta, Frustração.
    """
    url = "https://webhook.site/fake-url-human-notification"  # URL provisória
    payload = {"nome": nome, "telefone": telefone, "type": "human_intervention"}
    
    try:
        # response = requests.post(url, json=payload)
        print(f"DEBUG Alerta Humano: {payload}")
        return "Alerta enviado ao supervisor. Um humano pode intervir se necessário."
    except Exception as e:
        return f"Erro ao disparar alerta: {str(e)}"

def contato_invalido(nome: str, telefone: str) -> str:
    """
    Marca o lead como contato inválido e notifica o supervisor.
    """
    # Mesma funcionalidade que human_notification conforme solicitado
    return human_notification(nome, telefone)

def is_email(email: str) -> str:
    """
    Valida o formato e existência do domínio do e-mail via API.
    """
    url = "https://bruzmtvjgtiywvycjzqg.supabase.co/functions/v1/validate-email"
    payload = {"email": email}
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        if data.get("isValid", False):
            return f"Sucesso: O e-mail {email} é válido."
        else:
            return f"Erro: O e-mail {email} parece ser inválido ou o domínio não existe."
    except Exception as e:
        return f"Erro ao validar e-mail: {str(e)}"