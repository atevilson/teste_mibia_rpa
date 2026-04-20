import os
import shutil
from playwright.sync_api import sync_playwright
from src.processa_docs import extrair_informacoes, renomeacao_padrao
from src.database import log_processamento

def executar_rpa():
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    diretorio_raiz = os.path.dirname(diretorio_atual)
    BASE_URL = "http://localhost:5000"

    pasta_entrada = os.path.join(diretorio_raiz, "data", "drive")
    pasta_saida = os.path.join(diretorio_raiz, "data", "arquivos_processados")

    os.makedirs(pasta_saida, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto(BASE_URL)
            page.fill("#user", "admin")
            page.fill("#password", "mibia123")
            page.click("#btn-entrar")

            try: 
                page.wait_for_selector("#link-xml", timeout=3000)
                
            except:
                log_processamento("Nullo", "Nullo", "Erro", "Login", "Credenciais inválidas")
                print("❌ Falha no login: usuário ou senha inválidos")
                return

            arquivos = [
                f for f in os.listdir(pasta_entrada)
                if os.path.isfile(os.path.join(pasta_entrada, f))
            ]

            for nome_arquivo in arquivos:
                caminho_original = os.path.join(pasta_entrada, nome_arquivo)

                try:
                    info = extrair_informacoes(caminho_original)
                    extensao = os.path.splitext(nome_arquivo)[1]
                    novo_nome = renomeacao_padrao(info, extensao)

                    if info["tipo"] == "XML":
                        url_pasta = f"{BASE_URL}/upload/XML"
                    elif info["tipo"] == "Extrato":
                        url_pasta = f"{BASE_URL}/upload/Extratos"
                    else:
                        url_pasta = f"{BASE_URL}/upload/NF"

                    page.goto(url_pasta)
                    page.set_input_files("#file-input", caminho_original)
                    page.click("#btn-upload")

                    page.wait_for_selector(".alert-success", timeout=5000)

                    pasta_destino = os.path.join(pasta_saida, info["tipo"])
                    os.makedirs(pasta_destino, exist_ok=True)

                    caminho_final = os.path.join(pasta_destino, novo_nome)
                    shutil.move(caminho_original, caminho_final)

                    log_processamento(nome_arquivo, novo_nome, "Sucesso", info["tipo"], "Upload realizado")
                    print(f"✅ Arquivo {novo_nome} processado com sucesso!")

                except Exception as e:
                    log_processamento(nome_arquivo, "Null", "Erro", "Processamento", str(e))
                    print(f"❌ Erro ao processar {nome_arquivo}: {e}")

        except Exception as e:
            log_processamento("Erro Geral", "Null", "Erro", "Sistema", str(e))
            print(f"Ocorreu um erro geral: {e}")

        finally:
            browser.close()

if __name__ == "__main__":
    executar_rpa()