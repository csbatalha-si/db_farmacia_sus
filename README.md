# 🏥 Sistema de Controle de Estoque e Dispensação — Farmácia SUS

Sistema completo de gestão farmacêutica e rastreabilidade de insumos (cateteres, sondas e dietas enterais), desenvolvido com foco em integridade de dados, regras clínicas automatizadas no banco de dados e auditoria operacional.

## 🎯 Problema Resolvido
Unidades de dispensação enfrentam desafios críticos como controle de cotas mensais por paciente, substituição de marcas equivalentes sem quebra de estoque, rastreabilidade de lotes por validade (PEPS) e auditoria de perdas. Este sistema centraliza essas regras diretamente no banco de dados para impedir falhas operacionais no balcão.

## 🛠️ Tecnologias Utilizadas
* **Banco de Dados:** MariaDB (InnoDB, Chaves Estrangeiras, Views Analíticas e Triggers de bloqueio/baixa automática)
* **Back-end & Interface Web:** Python 3, Streamlit e Pandas
* **Relatórios & Documentos:** FPDF2 (emissão de comprovantes individuais e guias consolidadas em PDF) e exportação CSV
* **Infraestrutura:** Arch Linux com rotinas automatizadas de backup via `systemd` timers

## ✨ Funcionalidades Principais
* **Equivalência Terapêutica (`grupo_equivalencia`):** Agrupa produtos de fabricantes distintos sob o mesmo código clínico para controle unificado de cota e consulta rápida de saldo na prateleira.
* **Blindagem via Triggers SQL:**
  * `valida_cota_mensal`: Bloqueia dispensações sem laudo vigente ou que ultrapassem o teto mensal autorizado para o grupo clínico.
  * `baixa_estoque_automatica`: Atualiza o saldo físico do lote instantaneamente após cada movimentação, impedindo saldo negativo.
* **Balcão de Dispensação Inteligente:** Filtro dinâmico de lotes ordenado pela validade mais próxima, cálculo em tempo real da cota restante do paciente e emissão/reimpressão de recibos em PDF (individuais ou agrupados em folha única).
* **Auditoria & Controle de Acesso (RBAC):** Separação de menus entre perfis (`FARMACEUTICO` vs. `ATENDENTE`), bloqueio de edição direta de saldo e registro obrigatório de justificativa para perdas, descartes e ajustes de inventário.
* **Relatórios Gerenciais:** Consolidação de saídas por período, grupo clínico, marca/fabricante e município de origem, com exportação pronta para planilhas.

## 🖼️ Telas do Sistema

### 1. 01 dispensacao
![01 dispensacao](imagens/01_dispensacao.png)

### 2. 02 pacientes laudos
![02 pacientes laudos](imagens/02_pacientes_laudos.png)

### 3. 03 Cadastro de pacientes Emisssao de laudos
![03 Cadastro de pacientes Emisssao de laudos](imagens/03_Cadastro%20de_pacientes_Emisssao%20de%20laudos.png)

### 4. 04 Gestao de Estoque e Catálogo
![04 Gestao de Estoque e Catálogo](imagens/04%20Gestao%20de%20Estoque%20e%20Cat%C3%A1logo.png)

### 5. 05 Gestao de Estoque  Ajuste Auditado
![05 Gestao de Estoque  Ajuste Auditado](imagens/05%20Gestao%20de%20Estoque%20_Ajuste%20Auditado.png)

### 6. 06 Gestao de Esoque Editar Lote
![06 Gestao de Esoque Editar Lote](imagens/06%20Gestao%20de%20Esoque_Editar%20Lote.png)

### 7. 07 Relatorio Gerenciais Dispensação aos Pacientes
![07 Relatorio Gerenciais Dispensação aos Pacientes](imagens/07%20Relatorio%20Gerenciais_Dispensa%C3%A7%C3%A3o%20aos%20Pacientes.png)

### 8. 08 Relatorio Gerencias  Todas as Saidas
![08 Relatorio Gerencias  Todas as Saidas](imagens/08%20Relatorio%20Gerencias%20_Todas%20as%20Saidas.png)

## 🚀 Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone git@github.com:csbatalha-si/db_farmacia_sus.git
   cd db_farmacia_sus
   ```

2. **Crie o banco de dados e importe a estrutura:**
   ```bash
   mariadb -e "CREATE DATABASE db_farmacia_sus;"
   mariadb db_farmacia_sus < schema.sql
   ```

3. **Configure o ambiente Python e instale as dependências:**
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Configure as credenciais locais:**
   Crie o arquivo `.streamlit/secrets.toml` com os dados de acesso ao seu MariaDB:
   ```toml
   [mysql]
   host = "localhost"
   user = "seu_usuario"
   password = "sua_senha"
   database = "db_farmacia_sus"
   ```

5. **Inicie a aplicação:**
   ```bash
   streamlit run app.py --server.port 8502
   ```

---
Desenvolvido por **Charles Batalha (CSB)** — Biblioteconomia & Gestão de Dados.
