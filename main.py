from src.bot_upload import executar_rpa
from src.database import init_db

if __name__ == "__main__":
    try:
        init_db()
        print("🤖 Iniciando Robô...")
        executar_rpa()
        print("🏁 Processo finalizado.")
    except Exception as e:
        print(f"Erro ao iniciar o sistema: {e}")