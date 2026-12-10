from flask import Flask, render_template, request, redirect, url_for, jsonify, abort, make_response, session
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'ctf6-local-development-key-change-me')
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax')

CHALLENGES = [
    {"id": 1, "name": "O Início!", "category": "Reconhecimento", "points": 100,
     "description": "Tudo começa com uma pista escondida nos recursos públicos desta página.",
     "hints": ["Nem tudo que o navegador renderiza aparece na tela.", "Confira o código-fonte HTML (Ctrl+U) e procure comentários."],
     "answer": "CTF6{Primeira_Flag}"},
    {"id": 2, "name": "Gateway Oculto", "category": "Enumeração Web", "points": 150,
     "description": "A pista anterior aponta para uma página escondida. Faça descoberta de conteúdo no servidor.",
     "hints": ["Pense em diretórios e nomes de páginas comuns.", "Use uma wordlist com ffuf ou Gobuster. O caminho descoberto contém 'hidden'."],
     "answer": "CTF6{Gateway_Encontrado}"},
    {"id": 3, "name": "Robôs Não Mentem", "category": "Reconhecimento", "points": 150,
     "description": "O gateway deixou uma orientação para os robôs de busca. Investigue as regras públicas do site.",
     "hints": ["Existe um arquivo padrão consultado por crawlers.", "Acesse /robots.txt e siga o caminho indicado em Disallow."],
     "answer": "CTF6{Robots_Expostos}"},
    {"id": 4, "name": "O Backup Esquecido", "category": "Análise de Arquivos", "points": 200,
     "description": "Um arquivo antigo preserva uma anotação da equipe de desenvolvimento. Encontre-o e leia seu conteúdo.",
     "hints": ["Desenvolvedores às vezes deixam cópias .bak, .old ou .zip.", "A pista está em /backup/old-site.bak. Leia o comentário sobre o próximo alvo."],
     "answer": "CTF6{Backup_Recuperado}"},
    {"id": 5, "name": "Acesso Quebrado", "category": "IDOR / Controle de Acesso", "points": 200,
     "description": "A API de perfil confia no identificador enviado pelo cliente. Investigue os registros de teste e encontre o registro especial.",
     "hints": ["Comece pela requisição /api/profile?id=1001 e observe o JSON retornado.", "Teste os identificadores em sequência. Existem registros entre 1001 e 1006; compare os campos e mensagens."],
     "answer": "CTF6{Acesso_Indevido}"},
    {"id": 6, "name": "A Porta Final", "category": "Inspeção de Código", "points": 300,
     "description": "Você encontrou o registro especial. Siga a última pista, investigue a página indicada e descubra onde o segredo foi deixado.",
     "hints": ["A resposta do registro 1006 indica uma página chamada /final-gate. Acesse-a no navegador.", "A página informa que o segredo não está no HTML. Inspecione o código-fonte e abra o arquivo JavaScript carregado por ela: /static/js/final-gate.js."],
     "answer": "CTF6{Bom Trabalho!}"},
]


def init_progress():
    session.setdefault('stage', 1)
    session.setdefault('solved', [])
    session.setdefault('score', 0)
    session.setdefault('hints_used', {})
    session.setdefault('attempts', 0)


@app.route('/')
def index():
    init_progress()
    return render_template('index.html', challenges=CHALLENGES,
                           stage=session['stage'], solved=session['solved'],
                           score=session['score'], hints_used=session['hints_used'],
                           attempts=session['attempts'], completed=len(session['solved']) == 6)


@app.route('/submit', methods=['POST'])
def submit():
    init_progress()
    cid = request.form.get('challenge_id', type=int)
    answer = request.form.get('answer', '').strip()
    if not cid or cid != session['stage'] or cid < 1 or cid > 6:
        session['flash_msg'] = ('error', 'Este desafio ainda não foi liberado.')
        return redirect(url_for('index'))
    session['attempts'] += 1
    challenge = CHALLENGES[cid - 1]
    if answer == challenge['answer']:
        session['solved'].append(cid)
        bonus = max(0, challenge['points'] - 50 * session['hints_used'].get(str(cid), 0))
        session['score'] += bonus
        session['stage'] = cid + 1
        session['flash_msg'] = ('success', f'Flag aceita! +{bonus} pontos. Próximo desafio liberado.')
        if cid == 6:
            session['flash_msg'] = ('success', 'CAMPANHA CONCLUÍDA! Você capturou a flag final: CTF6{Bom Trabalho!}')
    else:
        session['flash_msg'] = ('error', 'Flag incorreta. Revise as pistas e tente novamente.')
    return redirect(url_for('index'))


@app.route('/hint/<int:cid>', methods=['POST'])
def hint(cid):
    init_progress()
    if cid != session['stage'] or cid < 1 or cid > 6:
        abort(404)
    used = session['hints_used'].get(str(cid), 0)
    hints = CHALLENGES[cid - 1]['hints']
    if used < len(hints):
        session['hints_used'][str(cid)] = used + 1
        session['flash_msg'] = ('hint', f'DICA {used + 1}: {hints[used]} (−50 pontos neste desafio).')
    else:
        session['flash_msg'] = ('hint', 'Você já consultou todas as dicas deste desafio.')
    return redirect(url_for('index'))


@app.route('/hidden-gateway')
def hidden_gateway():
    return '''<!doctype html><html lang="pt-br"><meta charset="utf-8"><title>Gateway Oculto</title><h1>Gateway encontrado</h1><p>Token de validação: <code>CTF6{Gateway_Encontrado}</code></p><p>A seguir: investigue as instruções destinadas aos robôs de busca.</p></html>'''


@app.route('/robots.txt')
def robots():
    return app.response_class('User-agent: *\nDisallow: /arquivo/nota-dos-robos.txt\n', mimetype='text/plain')


@app.route('/arquivo/nota-dos-robos.txt')
def robots_note():
    return app.response_class('CTF6{Robots_Expostos}\nO próximo alvo é um backup antigo em /backup/old-site.bak\n', mimetype='text/plain')


@app.route('/backup/old-site.bak')
def backup():
    body = ('# CTF6 — anotação de implantação antiga\n'
            '# Flag: CTF6{Backup_Recuperado}\n'
            '# A seguir: inspecione a API de perfil e teste se o ID do objeto é confiável. Exemplo: /api/profile?id=1001\n')
    return app.response_class(body, mimetype='text/plain')


@app.route('/api/profile')
def profile():
    # Vulnerabilidade intencional e isolada: registros fictícios, sem dados reais.
    profile_id = request.args.get('id', '1001')
    records = {
        '1001': {'id': 1001, 'usuario': 'visitante', 'perfil': 'jogador', 'mensagem': 'Este é seu perfil de laboratório. O próximo registro pode revelar mais.'},
        '1002': {'id': 1002, 'usuario': 'blue_team', 'perfil': 'analista', 'mensagem': 'Registro de teste 2 de 6. Continue a enumeração.'},
        '1003': {'id': 1003, 'usuario': 'web_admin', 'perfil': 'editor', 'mensagem': 'Registro de teste 3 de 6. O identificador é previsível.'},
        '1004': {'id': 1004, 'usuario': 'backup_service', 'perfil': 'serviço', 'mensagem': 'Registro de teste 4 de 6. Ainda não é o registro especial.'},
        '1005': {'id': 1005, 'usuario': 'red_operator', 'perfil': 'operador', 'mensagem': 'Registro de teste 5 de 6. Tente o próximo identificador.'},
        '1006': {'id': 1006, 'usuario': 'root_archive', 'perfil': 'restrito', 'flag': 'CTF6{Acesso_Indevido}', 'mensagem': 'REGISTRO ESPECIAL ENCONTRADO. Próxima etapa: acesse /final-gate e descubra onde o segredo final foi armazenado.'},
    }
    return jsonify(records.get(profile_id, {'erro': 'perfil não encontrado'}))


@app.route('/final-gate')
def final_gate():
    page = '''<!doctype html>
<html lang="pt-br"><head><meta charset="utf-8"><title>CTF 6 — A Porta Final</title></head>
<body style="background:#090914;color:#f5f2fa;font:18px Arial;padding:40px">
<h1>A Porta Final</h1>
<p>Você chegou até aqui. A última flag não está escrita diretamente nesta página.</p>
<p>Investigue os recursos que o navegador carrega para descobrir onde o segredo foi deixado.</p>
<!-- CTF6: a interface carrega um script auxiliar. Inspecione os recursos desta página. -->
<script src="/static/js/final-gate.js"></script>
</body></html>'''
    return make_response(page)


@app.route('/health')
def health():
    return jsonify(status='ok', app='CTF 6')


@app.route('/reset', methods=['POST'])
def reset():
    session.clear()
    return redirect(url_for('index'))


@app.context_processor
def inject_flash():
    return {'flash_msg': session.pop('flash_msg', None)}


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
