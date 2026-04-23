import streamlit as st
import random
import time

# A aparência do nosso app
st.set_page_config(page_title="O Jogo Não Pode", layout="centered")

# --- INICIALIZAÇÃO DE MEMÓRIA (SESSION STATE) ---
if 'tela_atual' not in st.session_state: st.session_state.tela_atual = 'registro'
if 'jogadores' not in st.session_state: st.session_state.jogadores = [''] * 10
if 'nomes_validos' not in st.session_state: st.session_state.nomes_validos = []
if 'modo_equipe' not in st.session_state: st.session_state.modo_equipe = ''
if 'equipe_azul' not in st.session_state: st.session_state.equipe_azul = []
if 'equipe_amarela' not in st.session_state: st.session_state.equipe_amarela = []
if 'tempo_turno' not in st.session_state: st.session_state.tempo_turno = 1
if 'modo_fim' not in st.session_state: st.session_state.modo_fim = 'Uma Volta'
if 'tempo_limite' not in st.session_state: st.session_state.tempo_limite = 10
if 'primeiro_jogador' not in st.session_state: st.session_state.primeiro_jogador = ""
if 'pontos_azul' not in st.session_state: st.session_state.pontos_azul = 0
if 'pontos_amarela' not in st.session_state: st.session_state.pontos_amarela = 0
if 'fim_do_tempo' not in st.session_state: st.session_state.fim_do_tempo = 0
if 'carta_atual' not in st.session_state: st.session_state.carta_atual = None
if 'carta_pulada' not in st.session_state: st.session_state.carta_pulada = None
if 'pode_pular' not in st.session_state: st.session_state.pode_pular = True

# Banco de palavras provisório (para testar a mecânica)
if 'banco_palavras' not in st.session_state:
    st.session_state.banco_palavras = [
        {"palavra": "Praia", "proibidas": ["Areia", "Mar", "Sol", "Verão", "Férias"]},
        {"palavra": "Computador", "proibidas": ["Tela", "Teclado", "Mouse", "Internet", "Digital"]},
        {"palavra": "Chocolate", "proibidas": ["Doce", "Cacau", "Barra", "Bolo", "Brigadeiro"]},
        {"palavra": "Futebol", "proibidas": ["Bola", "Gol", "Campo", "Jogador", "Time"]},
        {"palavra": "Carro", "proibidas": ["Roda", "Dirigir", "Estrada", "Motor", "Veículo"]}
    ]

# Função para navegar entre as telas
def ir_para(tela):
    st.session_state.tela_atual = tela
    st.rerun()

# --- TELA 1: REGISTRO DE JOGADORES ---
if st.session_state.tela_atual == 'registro':
    st.title("Registre os jogadores")
    st.write("Forneça os nomes (entre 4 e 10):")

    for i in range(10):
        st.session_state.jogadores[i] = st.text_input(f"Jogador {i+1}", value=st.session_state.jogadores[i], key=f"input_{i}")

    if st.button("CONFIRMAR", use_container_width=True):
        st.session_state.nomes_validos = [nome.strip() for nome in st.session_state.jogadores if nome.strip()]
        if len(st.session_state.nomes_validos) < 4:
            st.error("Preciso de pelo menos 4 jogadores para começar a brincadeira!")
        else:
            ir_para('formar_equipes')

# --- TELA 2: COMO FORMAR EQUIPES ---
elif st.session_state.tela_atual == 'formar_equipes':
    st.title("Como formar equipes")
    
    st.session_state.modo_equipe = st.radio("Escolha a modalidade:", ["SORTEAR EQUIPE", "ESCOLHER EQUIPE"])
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("VOLTAR", use_container_width=True):
            ir_para('registro')
    with col2:
        if st.button("CONFIRMAR", use_container_width=True):
            if st.session_state.modo_equipe == "SORTEAR EQUIPE":
                nomes = st.session_state.nomes_validos.copy()
                random.shuffle(nomes)
                meio = len(nomes) // 2
                st.session_state.equipe_azul = nomes[:meio]
                st.session_state.equipe_amarela = nomes[meio:]
            ir_para('equipes')

# --- TELA 3: EQUIPES ---
elif st.session_state.tela_atual == 'equipes':
    st.title("EQUIPES")
    
    if st.session_state.modo_equipe == "SORTEAR EQUIPE":
        st.subheader("🔵 Equipe Azul")
        for nome in st.session_state.equipe_azul:
            st.markdown(f"- {nome}")
            
        st.subheader("🟡 Equipe Amarela")
        for nome in st.session_state.equipe_amarela:
            st.markdown(f"- {nome}")
            
    elif st.session_state.modo_equipe == "ESCOLHER EQUIPE":
        st.write("Defina a equipe de cada jogador:")
        for nome in st.session_state.nomes_validos:
            st.radio(nome, ["🔵 Azul", "🟡 Amarelo"], horizontal=True, key=f"cor_{nome}")
            
    col1, col2 = st.columns(2)
    with col1:
        if st.button("VOLTAR", use_container_width=True):
            ir_para('formar_equipes')
    with col2:
        if st.button("CONFIRMAR", use_container_width=True):
            if st.session_state.modo_equipe == "ESCOLHER EQUIPE":
                st.session_state.equipe_azul = []
                st.session_state.equipe_amarela = []
                for nome in st.session_state.nomes_validos:
                    if st.session_state[f"cor_{nome}"] == "🔵 Azul":
                        st.session_state.equipe_azul.append(nome)
                    else:
                        st.session_state.equipe_amarela.append(nome)
            ir_para('cronometro')

# --- TELA 4: CRONÔMETRO DO TURNO ---
elif st.session_state.tela_atual == 'cronometro':
    st.title("Cronômetro do turno")
    st.write("Defina o tempo para cada equipe adivinhar as palavras:")
    
    st.session_state.tempo_turno = st.slider("Minutos por turno:", min_value=1, max_value=5, value=st.session_state.tempo_turno)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("VOLTAR", use_container_width=True):
            ir_para('equipes')
    with col2:
        if st.button("CONFIRMAR", use_container_width=True):
            ir_para('fim_do_jogo')

# --- TELA 5: FIM DO JOGO ---
elif st.session_state.tela_atual == 'fim_do_jogo':
    st.title("Fim do Jogo")
    st.write("Quando a partida deve acabar?")
    
    opcoes_fim = ["Uma Volta", "Duas Voltas", "Três Voltas", "Baseado em Tempo"]
    idx_atual = opcoes_fim.index(st.session_state.modo_fim) if st.session_state.modo_fim in opcoes_fim else 0
    st.session_state.modo_fim = st.radio("Selecione a regra:", opcoes_fim, index=idx_atual)
    
    if st.session_state.modo_fim == "Baseado em Tempo":
        st.session_state.tempo_limite = st.selectbox("Duração total (minutos):", [10, 15, 20])
        
    col1, col2 = st.columns(2)
    with col1:
        if st.button("VOLTAR", use_container_width=True):
            ir_para('cronometro')
    with col2:
        if st.button("COMEÇAR JOGO", use_container_width=True):
            if not st.session_state.primeiro_jogador:
                st.session_state.primeiro_jogador = random.choice(st.session_state.nomes_validos)
            ir_para('sorteio_inicial')

# --- TELA 6: SORTEIO DO PRIMEIRO JOGADOR ---
elif st.session_state.tela_atual == 'sorteio_inicial':
    st.title("Inicie o jogo pelo jogador:")
    
    st.markdown(f"<h2 style='text-align: center; color: #ff4b4b; margin-top: 30px; margin-bottom: 30px;'>{st.session_state.primeiro_jogador}</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("SORTEAR NOVAMENTE", use_container_width=True):
            st.session_state.primeiro_jogador = random.choice(st.session_state.nomes_validos)
            st.rerun()
    with col2:
        if st.button("CONFIRMAR", use_container_width=True):
            ir_para('entregar_celular')

# --- TELA 7: ENTREGAR O CELULAR ---
elif st.session_state.tela_atual == 'entregar_celular':
    st.markdown(f"<h3 style='text-align: center; margin-top: 50px;'>ENTREGUE O CELULAR PARA O JOGADOR</h3>", unsafe_allow_html=True)
    st.markdown(f"<h1 style='text-align: center; color: #0083B8; font-size: 50px;'>{st.session_state.primeiro_jogador}</h1>", unsafe_allow_html=True)
    
    st.write("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.write("") 
        if st.button("MOSTRAR CARTA", use_container_width=True, type="primary"):
            st.session_state.fim_do_tempo = time.time() + (st.session_state.tempo_turno * 60)
            st.session_state.carta_atual = random.choice(st.session_state.banco_palavras)
            st.session_state.carta_pulada = None
            st.session_state.pode_pular = True
            ir_para('tela_do_jogo')
            
    st.markdown("<p style='text-align: center; font-size: 12px; color: gray;'>Ao selecionar MOSTRAR CARTA, o cronômetro inicia a contagem regressiva.</p>", unsafe_allow_html=True)

# --- TELA 8: O JOGO TÁ ROLANDO ---
elif st.session_state.tela_atual == 'tela_do_jogo':
    tempo_restante = int(st.session_state.fim_do_tempo - time.time())
    
    # SE O TEMPO ACABOU (Verificação do Servidor)
    if tempo_restante <= 0:
        st.error("⏰ O TEMPO ACABOU!")
        st.markdown("<h3 style='text-align: center;'>A rodada encerrou.</h3>", unsafe_allow_html=True)
        if st.button("PRÓXIMO JOGADOR", use_container_width=True, type="primary"):
            st.success("Lógica de trocar de jogador em construção...")
            # Aqui entrará a lógica de alternar times no próximo passo
    
    # SE AINDA TEM TEMPO
    else:
        # Placar 
        col_pts1, col_pts2 = st.columns(2)
        col_pts1.info(f"🔵 Azul: {st.session_state.pontos_azul}")
        col_pts2.warning(f"🟡 Amarela: {st.session_state.pontos_amarela}")

        # O PULO DO GATO: Cronômetro em JavaScript rodando direto no navegador (celular do usuário)
        html_cronometro = f"""
        <div id="relogio" style="font-size: 35px; font-weight: bold; color: #333; text-align: center; background-color: #f0f2f6; padding: 10px; border-radius: 10px; margin-bottom: 20px;">
            Calculando...
        </div>
        <script>
            // Pega o tempo final gerado pelo Python e converte para milissegundos
            var countDownDate = {st.session_state.fim_do_tempo} * 1000;
            
            var x = setInterval(function() {{
                var now = new Date().getTime();
                var distance = countDownDate - now;
                
                var minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
                var seconds = Math.floor((distance % (1000 * 60)) / 1000);
                
                if (distance < 0) {{
                    clearInterval(x);
                    document.getElementById("relogio").innerHTML = "⏰ TEMPO ESGOTADO!";
                    document.getElementById("relogio").style.color = "white";
                    document.getElementById("relogio").style.backgroundColor = "#ff4b4b";
                }} else {{
                    // Adiciona um zero à esquerda se for menor que 10
                    if(seconds < 10) {{ seconds = "0" + seconds; }}
                    document.getElementById("relogio").innerHTML = "⏳ " + minutes + ":" + seconds;
                }}
            }}, 1000);
        </script>
        """
        # Injeta o código HTML/JS dentro da interface do Streamlit
        st.components.v1.html(html_cronometro, height=85)

        st.write("---")
        
        # Carta Principal
        st.markdown(f"<h1 style='text-align:center; font-size: 50px;'>{st.session_state.carta_atual['palavra']}</h1>", unsafe_allow_html=True)
        
        # Palavras Proibidas
        st.markdown("<h4 style='text-align:center; color:gray;'>PROIBIDO DIZER:</h4>", unsafe_allow_html=True)
        for proibida in st.session_state.carta_atual['proibidas']:
            st.markdown(f"<h3 style='text-align:center; color:#ff4b4b;'>{proibida}</h3>", unsafe_allow_html=True)
            
        st.write("---")
        
        # Botões de Ação
        colA, colB = st.columns(2)
        with colA:
            if st.button("❌ NÃO PODE", use_container_width=True):
                st.session_state.pontos_amarela += 1 # Provisório
                st.session_state.carta_atual = random.choice(st.session_state.banco_palavras)
                st.session_state.pode_pular = True 
                st.rerun()
        with colB:
            if st.button("✅ ACERTOU", use_container_width=True):
                st.session_state.pontos_azul += 1 # Provisório
                st.session_state.carta_atual = random.choice(st.session_state.banco_palavras)
                st.session_state.pode_pular = True 
                st.rerun()
                
        st.write("")
        
        # Lógica de Pular/Voltar
        if st.session_state.pode_pular:
            if st.button("PULAR CARTA (1x)", use_container_width=True):
                st.session_state.carta_pulada = st.session_state.carta_atual
                st.session_state.carta_atual = random.choice(st.session_state.banco_palavras)
                st.session_state.pode_pular = False
                st.rerun()
        else:
            if st.button("VOLTAR PARA CARTA ANTERIOR", use_container_width=True):
                temporaria = st.session_state.carta_atual
                st.session_state.carta_atual = st.session_state.carta_pulada
                st.session_state.carta_pulada = temporaria
                st.rerun()
