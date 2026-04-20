import os
import re
import xmltodict
from PyPDF2 import PdfReader

def _parse_xml(caminho_arquivo):
    with open(caminho_arquivo, 'r', encoding='utf-8') as file:
        dados = xmltodict.parse(file.read())
        info_nfe = dados.get('nfeProc', {}).get('NFe', {}).get('infNFe') or \
                  dados.get('NFe', {}).get('infNFe', {})

        if not info_nfe:
            return None

        nome = info_nfe.get('emit', {}).get('xNome', 'Empresa_Desconhecida')
        data_full = info_nfe.get('ide', {}).get('dhEmi', '0000-00-00')
        
        return {
            "empresa": nome.replace(" ", "_"),
            "tipo": "XML",
            "data": data_full[:10] if isinstance(data_full, str) else "0000-00-00"
        }

def _parse_pdf(caminho_arquivo):
    reader = PdfReader(caminho_arquivo)
    texto = "\n".join([page.extract_text() or "" for page in reader.pages])

    is_extrato = "EXTRATO" in texto.upper()
    tipo = "Extrato" if is_extrato else "NF"
    padrao_nome = r"Banco:\s*(.*)" if is_extrato else r"Prestador:\s*(.*)"

    empresa_match = re.search(padrao_nome, texto)
    data_match = re.search(r"(\d{2})/(\d{2})/(\d{4})", texto)

    empresa = empresa_match.group(1).strip() if empresa_match else "Desconhecida"
    data = "0000-00-00"
    if data_match:
        dia, mes, ano = data_match.groups()
        data = f"{ano}-{mes}-{dia}"

    return {"empresa": empresa, "tipo": tipo, "data": data}

def extrair_informacoes(caminho_arquivo):
    ext = os.path.splitext(caminho_arquivo)[1].lower()
    
    info_padrao = {"empresa": "Desconhecida", "tipo": "Desconhecido", "data": "0000-00-00"}

    if ext == ".xml":
        return _parse_xml(caminho_arquivo) or info_padrao
    elif ext == ".pdf":
        return _parse_pdf(caminho_arquivo)
    
    return info_padrao

def renomeacao_padrao(info, extensao):
    return f"{info['data']}_{info['empresa'].replace(' ', '_')}_{info['tipo']}{extensao}"