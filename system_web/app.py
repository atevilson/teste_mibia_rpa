from flask import Flask, render_template_string, request, redirect, url_for, session
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

app.secret_key = 'secret_key'

BASE_TEMPLATE = '''
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <title>Empresa teste</title>
</head>
<body class="bg-light">
    <div class="container mt-5" style="max-width: 600px;">
        <div class="card shadow p-4">
            {{ content | safe }}
        </div>
    </div>
</body>
</html>
'''

@app.route('/')
def login():
    session.clear()
    session['logado'] = False
    html = '''
        <h2 class="mb-4">🔒 Login - Empresa Teste</h2>
        <form action="/autenticar" method="post">
            <div class="mb-3">
                <label>Usuário:</label>
                <input type="text" id="user" name="user" class="form-control" required>
            </div>
            <div class="mb-3">
                <label>Senha:</label>
                <input type="password" id="password" name="password" class="form-control" required>
            </div>
            <button type="submit" id="btn-entrar" class="btn btn-primary w-100">Entrar</button>
        </form>
    '''
    return render_template_string(BASE_TEMPLATE, content=html)

@app.route('/autenticar', methods=['POST'])
def autenticar():
    if request.form.get('user') == "admin" and request.form.get('password') == "mibia123":
        session['logado'] = True
        return redirect(url_for('dashboard'))
    return "<h1>Erro</h1><p>Credenciais inválidas.</p><a href='/'>Voltar</a>", 401

@app.route('/dashboard')
def dashboard():
    if not session.get('logado'):
        return redirect(url_for('login'))
    html = '''
        <h2>📂 Sistema Empresa Teste</h2>
        <p class="text-muted">Selecione o diretório de destino:</p>
        <div class="list-group">
            <a href="/upload/XML" class="list-group-item list-group-item-action" id="link-xml">📥 Upload XML</a>
            <a href="/upload/NF" class="list-group-item list-group-item-action" id="link-nf">📥 Upload NF</a>
            <a href="/upload/Extratos" class="list-group-item list-group-item-action" id="link-extratos">📥 Upload Extratos</a>
        </div>
        <hr>
        <a href="/" class="btn btn-sm btn-outline-secondary">Sair</a>
    '''
    return render_template_string(BASE_TEMPLATE, content=html)

@app.route('/upload/<tipo>', methods=['GET', 'POST'])
def upload_page(tipo):
    if not session.get('logado'):
        return redirect(url_for('login'))
    if request.method == 'POST':
        file = request.files.get('file')
        if not file or file.filename == "":
            return render_template_string(BASE_TEMPLATE, content=f'''
                <div class="alert alert-danger">Erro! Nenhum arquivo selecionado.</div>
                <a href="/dashboard" class="btn btn-primary">Voltar ao Dashboard</a>
            ''')
        if file:
            os.makedirs(f'uploads_sistema/{tipo}', exist_ok=True)
            file.save(os.path.join('uploads_sistema', tipo, secure_filename(file.filename)))
            return render_template_string(BASE_TEMPLATE, content=f'''
                <div class="alert alert-success">Sucesso! Arquivo enviado.</div>
                <a href="/dashboard" class="btn btn-primary">Voltar ao Dashboard</a>
            ''')
    
    html = f'''
        <h2>Upload: {tipo}</h2>
        <form method="post" enctype="multipart/form-data">
            <div class="mb-3">
                <input type="file" name="file" id="file-input" class="form-control">
            </div>
            <button type="submit" id="btn-upload" class="btn btn-success w-100">Processar Arquivo</button>
        </form>
        <a href="/dashboard" class="btn btn-link mt-2">Cancelar</a>
    '''
    return render_template_string(BASE_TEMPLATE, content=html)

if __name__ == '__main__':
    app.run(port=5000, debug=True)