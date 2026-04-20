# Teste RPA

Desafio Prático MIBIA Digital: "End-to-End RPA & Dashboard"

---

## 📖 Descrição do Projeto
Este projeto consiste em um sistema de automação (RPA) de ponta a ponta, projetado para processar, classificar e organizar documentos NFS e extratos bancários automaticamente. O sistema lê arquivos em formatos (XML e PDF), extrai dados estruturados e não estruturados, renomeia os arquivos conforme um padrão de governança de dados e os distribui em um sistema de destino, monitorando cada etapa em um Dashboard em tempo real.

## 🚀 Arquitetura e Fluxo de Dados
O sistema é composto por quatro módulos integrados:

1.  **Entrada (Input):** Monitoramento de diretórios para novos documentos.
2.  **Motor de Identificação (Processor):** Analisador híbrido que utiliza `xmltodict` para arquivos estruturados e `Regex` (Expressões Regulares) para documentos não estruturados (PDF).
3.  **Sistema Destino (Web App):** Interface Flask que simula um repositório legado para upload organizado de arquivos.
4.  **Monitoramento (Dashboard):** Painel em Streamlit para visualização de logs, métricas de processamento e status dos arquivos.

## 🛠 Tecnologias Utilizadas
* **Linguagem:** Python 3.10+
* **Processamento de Dados:** `xmltodict`, `PyPDF2`, `re`.
* **Web & Dashboard:** Flask, Streamlit.
* **Banco de Dados:** SQLite3.
* **Governança:** `werkzeug.utils.secure_filename`.

## ⚙️ Como Executar

### Pré-requisitos
Certifique-se de ter o Python instalado. Clone o repositório e instale as dependências necessárias através do arquivo `requirements.txt`:

```bash
# Instale as dependências
pip install -r requirements.txt

# Iniciar o Sistema Legado (Flask)
python app_sistema/app.py

# Visualizar o Dashboard (Streamlit):
streamlit run dashboard/app.py