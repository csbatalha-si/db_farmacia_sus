import streamlit as st
import mysql.connector
import pandas as pd
import time
from datetime import date, datetime
from fpdf import FPDF

def gerar_recibo_pdf(dados):
    pdf = FPDF(orientation="P", unit="mm", format="A5")
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=10)
    
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "SISTEMA UNICO DE SAUDE - SUS", ln=True, align="C")
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, "COMPROVANTE DE DISPENSACAO DE INSUMOS", ln=True, align="C")
    pdf.ln(3)
    pdf.line(10, pdf.get_y(), 138, pdf.get_y())
    pdf.ln(4)

    campos = [
        ("Protocolo:", f"#{dados['id_mov']}"),
        ("Data / Hora:", dados['data_hora']),
        ("Paciente:", dados['paciente']),
        ("Insumo:", dados['insumo']),
        ("Grupo Clinico:", dados['grupo']),
        ("Lote / Validade:", f"{dados['lote']} (Val: {dados['validade']})"),
        ("Modalidade:", dados['modalidade']),
        ("Quantidade Entregue:", f"{dados['qtd']} unidade(s)"),
        ("Responsavel Entrega:", dados['atendente'])
    ]

    for rotulo, valor in campos:
        pdf.set_x(10)
        pdf.set_font("Helvetica", "B", 9)
        pdf.cell(42, 6, rotulo.encode("latin-1", "replace").decode("latin-1"), border=0)
        pdf.set_font("Helvetica", "", 9)
        pdf.multi_cell(86, 6, str(valor).encode("latin-1", "replace").decode("latin-1"))

    pdf.ln(10)
    pdf.line(25, pdf.get_y(), 123, pdf.get_y())
    pdf.set_font("Helvetica", "", 8)
    pdf.cell(0, 5, "Assinatura do Paciente ou Responsavel pelo Recebimento", ln=True, align="C")
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 7)
    pdf.cell(0, 4, "Documento gerado eletronicamente - Auditoria Farmacia SUS", ln=True, align="C")
    return bytes(pdf.output())

def gerar_recibo_multiplo_pdf(paciente, atendente, itens_df):
    pdf = FPDF(orientation="P", unit="mm", format="A5")
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=10)

    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 7, "SISTEMA UNICO DE SAUDE - SUS", ln=True, align="C")
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "GUIA CONSOLIDADA DE RETIRADA DE INSUMOS", ln=True, align="C")
    pdf.ln(2)
    pdf.line(10, pdf.get_y(), 138, pdf.get_y())
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(25, 5, "Paciente:", border=0)
    pdf.set_font("Helvetica", "", 9)
    pdf.multi_cell(103, 5, str(paciente).encode("latin-1", "replace").decode("latin-1"))

    pdf.set_x(10)
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(25, 5, "Emissao:", border=0)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(103, 5, datetime.now().strftime("%d/%m/%Y %H:%M"), ln=True)

    pdf.set_x(10)
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(25, 5, "Atendente:", border=0)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(103, 5, str(atendente).encode("latin-1", "replace").decode("latin-1"), ln=True)
    pdf.ln(3)

    # Cabeçalho da Tabela de Itens (Largura útil total = 128mm)
    pdf.set_x(10)
    pdf.set_font("Helvetica", "B", 8)
    pdf.cell(14, 6, "Prot.", border=1, align="C")
    pdf.cell(56, 6, "Insumo / Produto", border=1)
    pdf.cell(24, 6, "Lote", border=1, align="C")
    pdf.cell(20, 6, "Validade", border=1, align="C")
    pdf.cell(14, 6, "Qtd", border=1, align="C", ln=True)

    pdf.set_font("Helvetica", "", 7.5)
    total_geral = 0
    for _, r in itens_df.iterrows():
        pdf.set_x(10)
        prot = f"#{r['Protocolo']}"
        item_txt = str(r["Insumo Entregue"])[:32].encode("latin-1", "replace").decode("latin-1")
        lote_txt = str(r["Lote"])[:13].encode("latin-1", "replace").decode("latin-1")
        val_txt = str(r["Validade Lote"])
        qtd_val = int(r["Qtd"])
        total_geral += qtd_val

        pdf.cell(14, 6, prot, border=1, align="C")
        pdf.cell(56, 6, item_txt, border=1)
        pdf.cell(24, 6, lote_txt, border=1, align="C")
        pdf.cell(20, 6, val_txt, border=1, align="C")
        pdf.cell(14, 6, str(qtd_val), border=1, align="C", ln=True)

    pdf.set_x(10)
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.cell(114, 6, "TOTAL DE UNIDADES PARA RETIRADA:", border=1, align="R")
    pdf.cell(14, 6, str(total_geral), border=1, align="C", ln=True)

    pdf.ln(10)
    pdf.line(25, pdf.get_y(), 123, pdf.get_y())
    pdf.set_x(10)
    pdf.set_font("Helvetica", "", 8)
    pdf.cell(128, 5, "Assinatura do Paciente ou Responsavel pela Retirada", ln=True, align="C")
    pdf.ln(2)
    pdf.set_x(10)
    pdf.set_font("Helvetica", "I", 7)
    pdf.cell(128, 4, "Guia Consolidada - Auditoria Farmacia SUS", ln=True, align="C")
    return bytes(pdf.output())


st.set_page_config(page_title="Farmácia SUS - Controle", layout="wide")

def conectar_banco():
    return mysql.connector.connect(
        host=st.secrets["mysql"]["host"],
        user=st.secrets["mysql"]["user"],
        password=st.secrets["mysql"]["password"],
        database=st.secrets["mysql"]["database"]
    )

if "usuario_logado" not in st.session_state:
    st.session_state["usuario_logado"] = None

if st.session_state["usuario_logado"] is None:
    st.title("🔐 Acesso ao Sistema - Farmácia SUS")
    
    with st.form("form_login"):
        login_input = st.text_input("Usuário (Login)")
        senha_input = st.text_input("Senha", type="password")
        botao_entrar = st.form_submit_button("Entrar")
        
        if botao_entrar:
            conn = conectar_banco()
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id_usuario, nome_usuario, perfil_acesso 
                FROM tbl_usuarios 
                WHERE login = %s AND senha_hash = SHA2(%s, 256) AND ativo = 1
            """
            cursor.execute(query, (login_input, senha_input))
            usuario = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if usuario:
                st.session_state["usuario_logado"] = usuario
                st.rerun()
            else:
                st.error("❌ Usuário ou senha inválidos, ou conta inativa.")

else:
    user = st.session_state["usuario_logado"]
    
    st.sidebar.success(f"👤 Logado como:\n**{user['nome_usuario']}**")
    st.sidebar.info(f"Perfil: {user['perfil_acesso']} (ID: {user['id_usuario']})")
    
    perfil = str(user.get("perfil_acesso", "")).upper()
    if perfil in ["FARMACEUTICO", "ADMIN"]:
        opcoes_menu = ["💊 Dispensação no Balcão", "🩺 Pacientes e Laudos", "📦 Estoque e Cadastros", "📈 Relatórios Gerenciais", "📊 Painel de Alertas"]
    else:
        opcoes_menu = ["💊 Dispensação no Balcão", "🩺 Pacientes e Laudos", "📊 Painel de Alertas"]

    menu = st.sidebar.radio(
        "Navegação:",
        opcoes_menu
    )
    
    if st.sidebar.button("Sair (Logout)"):
        st.session_state["usuario_logado"] = None
        st.rerun()

    conn = conectar_banco()

    if menu == "💊 Dispensação no Balcão":
        st.title("💊 Atendimento e Dispensação de Insumos")
        st.markdown("Ao escolher o insumo, a lista ao lado exibirá **apenas os lotes disponíveis** com o nome completo do produto.")

        df_pacientes = pd.read_sql("SELECT id_paciente, nome_paciente FROM tbl_pacientes ORDER BY nome_paciente", conn)
        df_insumos = pd.read_sql("SELECT id_insumo, nome_item, grupo_equivalencia FROM tbl_insumos ORDER BY nome_item", conn)
        df_lotes = pd.read_sql("""
            SELECT l.id_lote, l.id_insumo, l.numero_lote, l.fabricante, l.data_validade, l.quantidade_atual, i.nome_item
            FROM tbl_estoque_lotes l
            INNER JOIN tbl_insumos i ON l.id_insumo = i.id_insumo
            WHERE l.quantidade_atual > 0
            ORDER BY l.data_validade ASC
        """, conn)

        opcoes_pacientes = {f"{row['id_paciente']} - {row['nome_paciente']}": row['id_paciente'] for _, row in df_pacientes.iterrows()}
        opcoes_insumos = {f"{row['id_insumo']} - {row['nome_item']} [{row['grupo_equivalencia']}]": row['id_insumo'] for _, row in df_insumos.iterrows()}

        col1, col2 = st.columns(2)
        
        with col1:
            paciente_selecionado = st.selectbox("1. Selecione o Paciente:", list(opcoes_pacientes.keys()))
            insumo_selecionado = st.selectbox("2. Selecione o Insumo:", list(opcoes_insumos.keys()))
            id_ins = int(opcoes_insumos[insumo_selecionado])

        with col2:
            df_lotes_filtrados = df_lotes[df_lotes['id_insumo'] == id_ins]
            
            if df_lotes_filtrados.empty:
                st.warning("⚠️ Estoque zerado! Não há lotes disponíveis para este insumo.")
                id_lot = None
            else:
                opcoes_lotes_filtrados = {
                    f"{row['nome_item']} | Lote: {row['numero_lote']} ({row['fabricante']}) | Val: {row['data_validade']} | Saldo: {row['quantidade_atual']}": row['id_lote'] 
                    for _, row in df_lotes_filtrados.iterrows()
                }
                lote_selecionado = st.selectbox("3. Selecione o Lote Físico (Ordenado por Validade):", list(opcoes_lotes_filtrados.keys()))
                id_lot = int(opcoes_lotes_filtrados[lote_selecionado])

            tipo_mov = st.selectbox("4. Tipo de Dispensação:", ["Dispensação Mensal", "Dispensação Quinzenal", "Dispensação Total mensal"])
            quantidade = st.number_input("5. Quantidade a Entregar:", min_value=1, step=1, value=1)

        st.divider()

        if st.button("✅ Confirmar Entrega ao Paciente", type="primary", disabled=(id_lot is None)):
            id_pac = int(opcoes_pacientes[paciente_selecionado])
            id_usu = int(user['id_usuario'])

            try:
                cursor = conn.cursor()
                sql_insert = """
                    INSERT INTO tbl_movimentacao_estoque 
                    (id_insumo, id_lote, id_paciente, id_usuario, tipo_movimentacao, quantidade, data_hora)
                    VALUES (%s, %s, %s, %s, %s, %s, NOW())
                """
                cursor.execute(sql_insert, (id_ins, id_lot, id_pac, id_usu, tipo_mov, quantidade))
                id_gerado = cursor.lastrowid
                conn.commit()
                cursor.close()

                info_lote_row = df_lotes_filtrados[df_lotes_filtrados["id_lote"] == id_lot].iloc[0]
                info_ins_row = df_insumos[df_insumos["id_insumo"] == id_ins].iloc[0]

                st.session_state["ultimo_recibo"] = {
                    "id_mov": id_gerado,
                    "data_hora": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
                    "paciente": paciente_selecionado.split(" - ", 1)[1],
                    "insumo": info_ins_row["nome_item"],
                    "grupo": info_ins_row["grupo_equivalencia"],
                    "lote": f"{info_lote_row['numero_lote']} ({info_lote_row['fabricante']})",
                    "validade": str(info_lote_row["data_validade"]),
                    "modalidade": tipo_mov,
                    "qtd": quantidade,
                    "atendente": user["nome_usuario"]
                }
                st.rerun()
                
            except mysql.connector.Error as err:
                conn.rollback()
                st.error(f"🛑 BLOQUEIO DO SISTEMA: {err.msg}")

        if "ultimo_recibo" in st.session_state and st.session_state["ultimo_recibo"]:
            rec = st.session_state["ultimo_recibo"]
            st.success(f"🎉 Dispensação Nº #{rec['id_mov']} registrada com sucesso para **{rec['paciente']}**!")
            pdf_bytes = gerar_recibo_pdf(rec)
            c_pdf1, c_pdf2 = st.columns([2, 1])
            with c_pdf1:
                st.download_button(
                    label="📥 Baixar Comprovante de Dispensação (PDF)",
                    data=pdf_bytes,
                    file_name=f"recibo_dispensacao_{rec['id_mov']}.pdf",
                    mime="application/pdf",
                    type="primary"
                )
            with c_pdf2:
                if st.button("✖️ Fechar Recibo"):
                    st.session_state["ultimo_recibo"] = None
                    st.rerun()

        st.divider()
        id_pac_vis = int(opcoes_pacientes[paciente_selecionado])
        st.subheader(f"📊 Situação da Cota Mensal: {paciente_selecionado.split(' - ', 1)[1]}")

        df_grupo = pd.read_sql(f"SELECT grupo_equivalencia FROM tbl_insumos WHERE id_insumo = {id_ins}", conn)
        grupo_atual = df_grupo.iloc[0]["grupo_equivalencia"]

        df_laudo_ativo = pd.read_sql(f"""
            SELECT li.cota_autorizada, DATE_FORMAT(DATE_ADD(l.data_emissao, INTERVAL l.validade_meses MONTH), '%d/%m/%Y') AS vencimento_laudo
            FROM tbl_laudos_paciente l
            INNER JOIN tbl_laudo_itens li ON l.id_laudo = li.id_laudo
            INNER JOIN tbl_insumos i ON li.id_insumo = i.id_insumo
            WHERE l.id_paciente = {id_pac_vis}
              AND i.grupo_equivalencia = '{grupo_atual}'
              AND NOW() BETWEEN l.data_emissao AND DATE_ADD(l.data_emissao, INTERVAL l.validade_meses MONTH)
            ORDER BY l.data_emissao DESC
            LIMIT 1
        """, conn)

        if df_laudo_ativo.empty:
            st.warning(f"⚠️ Este paciente não possui laudo vigente autorizado para o grupo clínico **{grupo_atual}**.")
        else:
            cota_aut = int(df_laudo_ativo.iloc[0]["cota_autorizada"])
            venc_laudo = df_laudo_ativo.iloc[0]["vencimento_laudo"]

            df_ret_mes = pd.read_sql(f"""
                SELECT COALESCE(SUM(m.quantidade), 0) AS total_mes
                FROM tbl_movimentacao_estoque m
                INNER JOIN tbl_insumos i ON m.id_insumo = i.id_insumo
                WHERE m.id_paciente = {id_pac_vis}
                  AND i.grupo_equivalencia = '{grupo_atual}'
                  AND m.tipo_movimentacao LIKE 'Dispens%'
                  AND MONTH(m.data_hora) = MONTH(NOW())
                  AND YEAR(m.data_hora) = YEAR(NOW())
            """, conn)

            retirado_mes = int(df_ret_mes.iloc[0]["total_mes"])
            saldo_restante = max(0, cota_aut - retirado_mes)

            st.caption(f"Grupo Clínico: **{grupo_atual}** | Laudo válido até: **{venc_laudo}**")
            m1, m2, m3 = st.columns(3)
            m1.metric("📄 Cota Autorizada (Mês)", f"{cota_aut} un.")
            m2.metric("📦 Já Retirado (Mês)", f"{retirado_mes} un.")
            m3.metric("✅ Saldo Disponível", f"{saldo_restante} un.")

        st.subheader(f"🔍 Estoque Disponível por Equivalência ({grupo_atual})")
        df_disp_grupo = pd.read_sql(f"""
            SELECT 
                i.nome_item AS `Marca / Insumo`,
                l.numero_lote AS `Lote`,
                l.fabricante AS `Fabricante`,
                DATE_FORMAT(l.data_validade, '%d/%m/%Y') AS `Validade`,
                l.quantidade_atual AS `Saldo Disponível`
            FROM tbl_estoque_lotes l
            INNER JOIN tbl_insumos i ON l.id_insumo = i.id_insumo
            WHERE i.grupo_equivalencia = '{grupo_atual}'
              AND l.quantidade_atual > 0
            ORDER BY l.data_validade ASC
        """, conn)

        if df_disp_grupo.empty:
            st.error(f"❌ Nenhum lote disponível em estoque para nenhuma marca do grupo **{grupo_atual}**.")
        else:
            total_grupo = int(df_disp_grupo["Saldo Disponível"].sum())
            st.metric(f"📦 Quantidade Total Disponível ({grupo_atual})", f"{total_grupo} unidades")
            st.dataframe(df_disp_grupo, use_container_width=True, hide_index=True)

        st.subheader(f"📋 Histórico de Dispensações: {paciente_selecionado.split(' - ', 1)[1]}")

        df_hist_pac = pd.read_sql(f"""
            SELECT 
                m.id_movimentacao AS `Protocolo`,
                DATE_FORMAT(l.data_validade, '%d/%m/%Y') AS `Validade Lote`,
                DATE_FORMAT(m.data_hora, '%d/%m/%Y %H:%i') AS `Data/Hora`,
                i.nome_item AS `Insumo Entregue`,
                i.grupo_equivalencia AS `Grupo`,
                l.numero_lote AS `Lote`,
                m.quantidade AS `Qtd`,
                m.tipo_movimentacao AS `Modalidade`,
                u.nome_usuario AS `Atendente`
            FROM tbl_movimentacao_estoque m
            INNER JOIN tbl_insumos i ON m.id_insumo = i.id_insumo
            INNER JOIN tbl_estoque_lotes l ON m.id_lote = l.id_lote
            INNER JOIN tbl_usuarios u ON m.id_usuario = u.id_usuario
            WHERE m.id_paciente = {id_pac_vis}
              AND m.tipo_movimentacao LIKE 'Dispens%'
            ORDER BY m.data_hora DESC
            LIMIT 20
        """, conn)

        if df_hist_pac.empty:
            st.info("ℹ️ Nenhuma dispensação registrada anteriormente para este paciente.")
        else:
            st.dataframe(df_hist_pac, use_container_width=True, hide_index=True)
            ultima = df_hist_pac.iloc[0]
            dados_reimp = {
                "id_mov": int(ultima["Protocolo"]),
                "data_hora": str(ultima["Data/Hora"]),
                "paciente": paciente_selecionado.split(" - ", 1)[1],
                "insumo": str(ultima["Insumo Entregue"]),
                "grupo": str(ultima["Grupo"]),
                "lote": str(ultima["Lote"]),
                "validade": str(ultima["Validade Lote"]),
                "modalidade": str(ultima["Modalidade"]),
                "qtd": int(ultima["Qtd"]),
                "atendente": str(ultima["Atendente"])
            }
            st.download_button(
                label="📥 Baixar Recibo PDF da Última Entrega Acima",
                data=gerar_recibo_pdf(dados_reimp),


                file_name=f"recibo_{paciente_selecionado.split(' - ', 1)[0]}.pdf",
                mime="application/pdf",
                type="primary"
            )

            st.markdown("##### 📑 Agrupar Múltiplas Saídas em Uma Única Folha (PDF)")
            opcoes_multi = {f"Prot. #{r['Protocolo']} | {r['Insumo Entregue']} ({r['Qtd']} un.) - {r['Data/Hora']}": r["Protocolo"] for _, r in df_hist_pac.iterrows()}
            selecionados_multi = st.multiselect("Selecione 2 ou mais protocolos para imprimir juntos:", list(opcoes_multi.keys()), default=list(opcoes_multi.keys())[:2] if len(opcoes_multi) >= 2 else list(opcoes_multi.keys()))
            if selecionados_multi:
                ids_escolhidos = [opcoes_multi[s] for s in selecionados_multi]
                df_selecionados = df_hist_pac[df_hist_pac["Protocolo"].isin(ids_escolhidos)]
                st.download_button(label=f"🖨️ Baixar Guia Única PDF ({len(ids_escolhidos)} itens selecionados)", data=gerar_recibo_multiplo_pdf(paciente_selecionado.split(" - ", 1)[1], user["nome_usuario"], df_selecionados), file_name=f"guia_consolidada_{paciente_selecionado.split(' - ', 1)[0]}.pdf", mime="application/pdf")

    elif menu == "🩺 Pacientes e Laudos":
        st.title("🩺 Cadastro de Pacientes e Emissão de Laudos")
        aba_pac, aba_laudo = st.tabs(["👤 Cadastrar Paciente", "📄 Emitir / Renovar Laudo"])

        with aba_pac:
            st.subheader("Novo Cadastro de Paciente")
            df_cols = pd.read_sql("SHOW COLUMNS FROM tbl_pacientes", conn)
            cols_reais = list(df_cols["Field"])

            with st.form("form_novo_paciente"):
                nome_pac = st.text_input("Nome Completo do Paciente:")
                mun_pac = st.text_input("Cidade / Município:", value="Belém") if "municipio" in cols_reais else "" 
                dt_nasc_pac = st.date_input("Data de Nascimento:", value=date(1980, 1, 1), min_value=date(1900, 1, 1), max_value=date.today()) if "data_nascimento" in cols_reais else None
                cns_pac = st.text_input("Cartão Nacional de Saúde (CNS):") if "cns" in cols_reais else ""
                cpf_pac = st.text_input("CPF:") if "cpf" in cols_reais else ""
                tel_pac = st.text_input("Telefone / Contato:") if "telefone" in cols_reais else ""

                if st.form_submit_button("💾 Salvar Paciente", type="primary"):
                    if len(nome_pac.strip()) < 3:
                        st.error("⚠️ Informe o nome completo do paciente.")
                    else:
                        try:
                            cur = conn.cursor()
                            campos = ["nome_paciente"]
                            valores = [nome_pac.strip()]
                            if "data_nascimento" in cols_reais and dt_nasc_pac is not None:
                                campos.append("data_nascimento")
                                valores.append(dt_nasc_pac)
                            for c_nome, c_val in [("municipio", mun_pac), ("cns", cns_pac), ("cpf", cpf_pac), ("telefone", tel_pac)]:
                                if c_nome in cols_reais and c_val.strip():
                                    campos.append(c_nome)
                                    valores.append(c_val.strip())
                            ph = ", ".join(["%s"] * len(campos))
                            cur.execute(f"INSERT INTO tbl_pacientes ({', '.join(campos)}) VALUES ({ph})", tuple(valores))
                            conn.commit()
                            cur.close()
                            st.success(f"✅ Paciente '{nome_pac.strip()}' cadastrado!")
                            time.sleep(1.2)
                            st.rerun()
                        except mysql.connector.Error as err:
                            conn.rollback()
                            st.error(f"❌ Erro: {err.msg}")

            st.divider()
            st.subheader("📋 Pacientes Cadastrados")
            st.dataframe(pd.read_sql("SELECT * FROM tbl_pacientes ORDER BY id_paciente DESC LIMIT 50", conn), use_container_width=True, hide_index=True)

        with aba_laudo:
            st.subheader("Emitir ou Renovar Laudo Médico")
            df_p = pd.read_sql("SELECT id_paciente, nome_paciente FROM tbl_pacientes ORDER BY nome_paciente", conn)
            df_i = pd.read_sql("SELECT id_insumo, nome_item, grupo_equivalencia FROM tbl_insumos ORDER BY nome_item", conn)

            if df_p.empty or df_i.empty:
                st.warning("⚠️ Cadastre pacientes e insumos primeiro.")
            else:
                op_p = {f"{r['id_paciente']} - {r['nome_paciente']}": r['id_paciente'] for _, r in df_p.iterrows()}
                op_i = {f"{r['id_insumo']} - {r['nome_item']} [{r['grupo_equivalencia']}]": r['id_insumo'] for _, r in df_i.iterrows()}

                with st.form("form_novo_laudo"):
                    pac_sel = st.selectbox("1. Paciente:", list(op_p.keys()))
                    ins_sel = st.selectbox("2. Insumo / Grupo Clínico:", list(op_i.keys()))
                    crm_med = st.text_input("CRM do Médico Prescritor (Ex: CRM-PA 12345):")
                    c1, c2, c3 = st.columns(3)
                    with c1:
                        dt_emissao = st.date_input("3. Emissão:", value=date.today())
                    with c2:
                        val_meses = st.number_input("4. Validade (Meses):", min_value=1, max_value=24, value=6)
                    with c3:
                        cota_mensal = st.number_input("5. Cota Mensal (Unidades):", min_value=1, step=5, value=90)

                    if st.form_submit_button("📄 Emitir Laudo Ativo", type="primary"):
                        try:
                            cur = conn.cursor()
                            if not crm_med.strip():
                                st.error("⚠️ Informe o CRM do médico prescritor.")
                                st.stop()
                            cur.execute("INSERT INTO tbl_laudos_paciente (id_paciente, crm_medico, data_emissao, validade_meses) VALUES (%s, %s, %s, %s)", (int(op_p[pac_sel]), crm_med.strip(), dt_emissao, int(val_meses)))
                            id_novo_laudo = cur.lastrowid
                            cur.execute("INSERT INTO tbl_laudo_itens (id_laudo, id_insumo, cota_autorizada) VALUES (%s, %s, %s)", (id_novo_laudo, int(op_i[ins_sel]), int(cota_mensal)))
                            conn.commit()
                            cur.close()
                            st.success(f"✅ Laudo Nº {id_novo_laudo} emitido com sucesso!")
                            time.sleep(1.5)
                            st.rerun()
                        except mysql.connector.Error as err:
                            conn.rollback()
                            st.error(f"❌ Erro: {err.msg}")

            st.divider()
            st.subheader("📑 Últimos Laudos Emitidos")
            df_laudos = pd.read_sql("""
                SELECT l.id_laudo AS `Laudo`, p.nome_paciente AS `Paciente`, i.nome_item AS `Item Prescrito`,
                       i.grupo_equivalencia AS `Grupo Clínico`, li.cota_autorizada AS `Cota Mensal`,
                       DATE_FORMAT(l.data_emissao, '%d/%m/%Y') AS `Emissão`,
                       DATE_FORMAT(DATE_ADD(l.data_emissao, INTERVAL l.validade_meses MONTH), '%d/%m/%Y') AS `Vencimento`
                FROM tbl_laudos_paciente l
                INNER JOIN tbl_pacientes p ON l.id_paciente = p.id_paciente
                INNER JOIN tbl_laudo_itens li ON l.id_laudo = li.id_laudo
                INNER JOIN tbl_insumos i ON li.id_insumo = i.id_insumo
                ORDER BY l.id_laudo DESC LIMIT 30
            """, conn)
            st.dataframe(df_laudos, use_container_width=True, hide_index=True)

    elif menu == "📦 Estoque e Cadastros":
        st.title("📦 Gestão de Estoque e Catálogo")
        t1, t2, t3, t4 = st.tabs(["📥 Novo Lote", "⚖️ Ajuste Auditado", "✏️ Editar Lote", "➕ Novo Insumo"])

        with t1:
            df_i = pd.read_sql("SELECT id_insumo, nome_item, grupo_equivalencia FROM tbl_insumos ORDER BY nome_item", conn)
            op_i = {f"{r['id_insumo']} - {r['nome_item']} [{r['grupo_equivalencia']}]": r['id_insumo'] for _, r in df_i.iterrows()}
            with st.form("f_lote"):
                s_i = st.selectbox("Insumo:", list(op_i.keys()))
                nl = st.text_input("Nº Lote:")
                fb = st.text_input("Fabricante:")
                vl = st.date_input("Validade:", min_value=date.today())
                qt = st.number_input("Qtd:", min_value=1, value=50)
                if st.form_submit_button("Salvar Lote") and nl and fb:
                    cur = conn.cursor()
                    cur.execute("INSERT INTO tbl_estoque_lotes (id_insumo, numero_lote, fabricante, data_validade, quantidade_atual) VALUES (%s,%s,%s,%s,%s)", (int(op_i[s_i]), nl.strip(), fb.strip(), vl, qt))
                    conn.commit()
                    st.success("✅ Lote salvo!")

        with t2:
            st.subheader("⚖️ Registro Auditado e Histórico")
            df_l = pd.read_sql("SELECT l.id_lote, l.id_insumo, l.numero_lote, l.fabricante, l.quantidade_atual, i.nome_item FROM tbl_estoque_lotes l JOIN tbl_insumos i ON l.id_insumo = i.id_insumo", conn)
            op_l = {f"{r['nome_item']} | Lote: {r['numero_lote']} (Saldo: {r['quantidade_atual']})": (r['id_lote'], r['id_insumo']) for _, r in df_l.iterrows()}
            with st.form("f_aj"):
                s_l = st.selectbox("Lote:", list(op_l.keys()))
                tp = st.selectbox("Tipo:", ["Perda / Avaria (-)", "Descarte por Vencimento (-)", "Ajuste de Inventário (-)", "Ajuste de Inventário (+)"])
                qa = st.number_input("Quantidade:", min_value=1, value=1)
                mt = st.text_input("Justificativa Obrigatória:")
                if st.form_submit_button("🔒 Registrar Ajuste", type="primary"):
                    if len(mt.strip()) < 5:
                        st.error("⚠️ Digite uma justificativa válida.")
                    else:
                        try:
                            cur = conn.cursor()
                            cur.execute("INSERT INTO tbl_movimentacao_estoque (id_insumo, id_lote, id_paciente, id_usuario, tipo_movimentacao, observacao, quantidade, data_hora) VALUES (%s,%s,NULL,%s,%s,%s,%s,NOW())", (int(op_l[s_l][1]), int(op_l[s_l][0]), int(user['id_usuario']), tp, mt.strip(), int(qa)))
                            conn.commit()
                            st.success("✅ Registrado!")
                            time.sleep(1)
                            st.rerun()
                        except mysql.connector.Error as e:
                            conn.rollback()
                            st.error(f"🛑 {e.msg}")
            st.divider()
            st.subheader("📋 Auditoria (Responsáveis e Justificativas)")
            st.dataframe(pd.read_sql("SELECT * FROM v_auditoria_movimentacoes LIMIT 50", conn), use_container_width=True, hide_index=True)

        with t3:
            df_tl = pd.read_sql("SELECT l.*, i.nome_item FROM tbl_estoque_lotes l JOIN tbl_insumos i ON l.id_insumo = i.id_insumo ORDER BY l.id_lote DESC", conn)
            op_ed = {f"ID {r['id_lote']} | {r['nome_item']} | Lote: {r['numero_lote']}": r['id_lote'] for _, r in df_tl.iterrows()}
            s_ed = st.selectbox("Lote para editar:", list(op_ed.keys()))
            d_at = df_tl[df_tl['id_lote'] == int(op_ed[s_ed])].iloc[0]
            with st.form("f_ed"):
                nnl = st.text_input("Lote:", value=str(d_at['numero_lote']))
                nfb = st.text_input("Fabricante:", value=str(d_at['fabricante']))
                nvl = st.date_input("Validade:", value=d_at['data_validade'])
                st.number_input("Saldo (Bloqueado):", value=int(d_at['quantidade_atual']), disabled=True)
                if st.form_submit_button("💾 Salvar"):
                    cur = conn.cursor()
                    cur.execute("UPDATE tbl_estoque_lotes SET numero_lote=%s, fabricante=%s, data_validade=%s WHERE id_lote=%s", (nnl.strip(), nfb.strip(), nvl, int(op_ed[s_ed])))
                    conn.commit()
                    st.success("✅ Atualizado!")
                    time.sleep(1)
                    st.rerun()

        with t4:
            with st.form("f_ins"):
                ni = st.text_input("Nome do Item:")
                ds = st.text_area("Descrição:")
                cm = st.text_input("CATMAT:")
                gr = st.text_input("Grupo Equivalência:").upper()
                em = st.number_input("Estoque Mínimo:", min_value=0, value=100)
                if st.form_submit_button("➕ Cadastrar") and ni and cm and gr:
                    cur = conn.cursor()
                    cur.execute("INSERT INTO tbl_insumos (nome_item, descricao, codigo_catmat, grupo_equivalencia, estoque_minimo) VALUES (%s,%s,%s,%s,%s)", (ni.strip(), ds.strip(), cm.strip(), gr.strip(), em))
                    conn.commit()
                    st.success("✅ Insumo cadastrado!")

    elif menu == "📈 Relatórios Gerenciais":
        st.title("📈 Relatórios Gerenciais para a Direção")
        st.markdown("Consolidação de saídas por **Grupo Clínico**, **Marca/Fabricante** e **Período**.")

        c_dt1, c_dt2, c_tipo = st.columns([1, 1, 2])
        with c_dt1:
            dt_ini = st.date_input("Data Inicial:", value=date.today().replace(day=1))
        with c_dt2:
            dt_fim = st.date_input("Data Final:", value=date.today())
        with c_tipo:
            escopo = st.selectbox("Escopo das Saídas:", [
                "Apenas Dispensações aos Pacientes",
                "Todas as Saídas (Dispensações + Perdas/Descartes)"
            ])

        filtro_sql = "m.tipo_movimentacao LIKE 'Dispens%'" if "Apenas" in escopo else "m.tipo_movimentacao NOT LIKE '%(+)%' AND m.tipo_movimentacao NOT LIKE '%Entrada%'"

        df_rel = pd.read_sql(f"""
            SELECT 
                m.id_movimentacao AS `Protocolo`,
                DATE_FORMAT(m.data_hora, '%d/%m/%Y %H:%i') AS `Data/Hora`,
                m.tipo_movimentacao AS `Tipo`,
                i.grupo_equivalencia AS `Grupo Clínico`,
                i.nome_item AS `Produto / Insumo`,
                l.fabricante AS `Marca / Fabricante`,
                l.numero_lote AS `Lote`,
                m.quantidade AS `Quantidade`,
                COALESCE(p.nome_paciente, 'Uso Interno / Estoque') AS `Paciente`,
                COALESCE(p.municipio, 'Uso Interno / Estoque') AS `Município`,
                u.nome_usuario AS `Responsável`
            FROM tbl_movimentacao_estoque m
            INNER JOIN tbl_insumos i ON m.id_insumo = i.id_insumo
            INNER JOIN tbl_estoque_lotes l ON m.id_lote = l.id_lote
            INNER JOIN tbl_usuarios u ON m.id_usuario = u.id_usuario
            LEFT JOIN tbl_pacientes p ON m.id_paciente = p.id_paciente
            WHERE DATE(m.data_hora) BETWEEN '{dt_ini}' AND '{dt_fim}'
              AND {filtro_sql}
            ORDER BY m.data_hora DESC
        """, conn)

        if df_rel.empty:
            st.info("ℹ️ Nenhuma movimentação encontrada para o período e filtro selecionados.")
        else:
            st.markdown("##### 🎛️ Filtros Rápidos (Estilo Excel)")
            f1, f2, f3, f4 = st.columns(4)
            with f1:
                op_grp = ["Todos"] + sorted(df_rel["Grupo Clínico"].dropna().unique().tolist())
                sel_grp = st.selectbox("Grupo Clínico:", op_grp)
            with f2:
                op_mrc = ["Todas"] + sorted(df_rel["Marca / Fabricante"].dropna().unique().tolist())
                sel_mrc = st.selectbox("Marca / Fabricante:", op_mrc)
            with f3:
                op_mun = ["Todos"] + sorted(df_rel["Município"].dropna().unique().tolist())
                sel_mun = st.selectbox("Município:", op_mun)
            with f4:
                op_pac = ["Todos"] + sorted(df_rel["Paciente"].dropna().unique().tolist())
                sel_pac = st.selectbox("Paciente / Destino:", op_pac)

            if sel_grp != "Todos":
                df_rel = df_rel[df_rel["Grupo Clínico"] == sel_grp]
            if sel_mrc != "Todas":
                df_rel = df_rel[df_rel["Marca / Fabricante"] == sel_mrc]
            if sel_mun != "Todos":
                df_rel = df_rel[df_rel["Município"] == sel_mun]
            if sel_pac != "Todos":
                df_rel = df_rel[df_rel["Paciente"] == sel_pac]

            st.divider()
            total_un = int(df_rel["Quantidade"].sum())
            pacientes_unicos = df_rel[df_rel["Paciente"] != "Uso Interno / Estoque"]["Paciente"].nunique()
            total_registros = len(df_rel)

            k1, k2, k3 = st.columns(3)
            k1.metric("📦 Total de Unidades", f"{total_un} un.")
            k2.metric("👥 Pacientes Atendidos", f"{pacientes_unicos}")
            k3.metric("🧾 Total de Registros", f"{total_registros}")

            st.divider()
            aba_grp, aba_mrc, aba_mun, aba_det = st.tabs([
                "🧬 Por Grupo Clínico",
                "🏷️ Por Marca / Fabricante",
                "🏙️ Por Município",
                "📋 Extrato Completo (Exportar)"
            ])

            with aba_grp:
                df_grp = df_rel.groupby("Grupo Clínico", as_index=False).agg(
                    Total_Unidades=("Quantidade", "sum"),
                    Atendimentos=("Protocolo", "count")
                ).sort_values(by="Total_Unidades", ascending=False)
                st.dataframe(df_grp, use_container_width=True, hide_index=True)

            with aba_mrc:
                df_mrc = df_rel.groupby(["Marca / Fabricante", "Produto / Insumo", "Grupo Clínico"], as_index=False).agg(
                    Total_Unidades=("Quantidade", "sum"),
                    Saidas=("Protocolo", "count")
                ).sort_values(by="Total_Unidades", ascending=False)
                st.dataframe(df_mrc, use_container_width=True, hide_index=True)

            with aba_mun:
                df_mun = df_rel.groupby("Município", as_index=False).agg(
                    Total_Unidades=("Quantidade", "sum"),
                    Pacientes_Unicos=("Paciente", "nunique"),
                    Atendimentos=("Protocolo", "count")
                ).sort_values(by="Total_Unidades", ascending=False)
                st.dataframe(df_mun, use_container_width=True, hide_index=True)

            with aba_det:
                st.dataframe(df_rel, use_container_width=True, hide_index=True)
                csv_bytes = df_rel.to_csv(index=False, sep=";", encoding="utf-8-sig").encode("utf-8-sig")
                st.download_button(
                    label="📥 Exportar Relatório para Excel / Google Sheets (CSV)",
                    data=csv_bytes,
                    file_name=f"relatorio_direcao_{dt_ini}_a_{dt_fim}.csv",
                    mime="text/csv",
                    type="primary"
                )

    elif menu == "📊 Painel de Alertas":
        st.title("🏥 Painel de Controle e Alertas")
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("📅 Validade")
            st.dataframe(pd.read_sql("SELECT * FROM v_alertas_vencimento WHERE `Status Validade` <> '✅ Regular'", conn), use_container_width=True)
        with c2:
            st.subheader("📊 Estoque Mínimo")
            st.dataframe(pd.read_sql("SELECT * FROM v_alertas_estoque_minimo WHERE `Status Abastecimento` <> '✅ Disponível'", conn), use_container_width=True)

    conn.close()
