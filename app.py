import dash
from dash import dcc, html, Input, Output
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd
import numpy as np

# ==========================================
# 1. TRATAMENTO DE DADOS (CARREGAMENTO ÚNICO)
# ==========================================
try:
    df = pd.read_excel('Acompanhamento_de_Vagas.xlsx')
    
    # Limpeza e normalização
    df['Interessante pra mim?'] = df['Interessante pra mim?'].astype(str).str.strip().str.capitalize()
    df['Interessante pra mim?'] = df['Interessante pra mim?'].replace({'Sim ': 'Sim', 'Nao': 'Não'}) 
    
    # Tratamento da coluna de salário
    df['Valor do Salário (R$)'] = pd.to_numeric(df['Valor do Salário (R$)'], errors='coerce')
    
    # Criar uma categoria mais agrupada de cargos para facilitar os filtros
    def agrupar_cargos(cargo):
        cargo = str(cargo).lower()
        if 'engenheiro' in cargo: return 'Engenharia de Software'
        if 'estagi' in cargo or 'estági' in cargo: return 'Estágio'
        if 'desenvolvedor' in cargo: return 'Desenvolvimento'
        if 'analista' in cargo: return 'Análise de TI'
        return 'Outros'
        
    df['Categoria_Cargo'] = df['Cargo'].apply(agrupar_cargos)
    
except Exception as e:
    df = pd.DataFrame()
    print("Erro ao carregar o arquivo Excel:", e)

# ==========================================
# 2. INICIALIZAÇÃO DO APP E ESTILOS
# ==========================================
# Usando o tema BOOTSTRAP para ter acesso a ícones e layout clean
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP, dbc.icons.FONT_AWESOME], suppress_callback_exceptions=True)
server = app.server

# Paleta de Cores Premium
COLORS = {
    'bg_sidebar': '#1e2124',
    'text_sidebar': '#f8f9fa',
    'bg_main': '#f4f6f9',
    'primary': '#3498db',
    'secondary': '#2c3e50',
    'accent': '#e74c3c'
}

# Estilos CSS embutidos
SIDEBAR_STYLE = {
    "position": "fixed", "top": 0, "left": 0, "bottom": 0,
    "width": "16rem", "padding": "2rem 1rem", "backgroundColor": COLORS['bg_sidebar'], "color": COLORS['text_sidebar']
}

CONTENT_STYLE = {
    "marginLeft": "18rem", "marginRight": "2rem", "padding": "2rem 1rem", "backgroundColor": COLORS['bg_main'], "minHeight": "100vh"
}

# ==========================================
# 3. COMPONENTES DO LAYOUT (SIDEBAR E CONTEÚDO)
# ==========================================

sidebar = html.Div([
    html.H4("JV Analytics", className="display-6 fw-bold text-center", style={"color": COLORS['primary']}),
    html.Hr(),
    html.P("Dashboard Profissional & Portfólio", className="lead text-center", style={"fontSize": "14px"}),
    dbc.Nav([
        dbc.NavLink([html.I(className="fa-solid fa-user me-2"), "Quem sou eu"], href="/", active="exact"),
        dbc.NavLink([html.I(className="fa-solid fa-graduation-cap me-2"), "Qualificações"], href="/qualificacoes", active="exact"),
        dbc.NavLink([html.I(className="fa-solid fa-code me-2"), "Skills"], href="/skills", active="exact"),
        dbc.NavLink([html.I(className="fa-solid fa-chart-pie me-2"), "Estudo de Mercado"], href="/estudo", active="exact"),
    ], vertical=True, pills=True, className="mt-4"),
    
    html.Div([
        html.Hr(),
        html.P("CP3 - Data Science", style={"fontSize": "12px", "textAlign": "center", "opacity": "0.6"})
    ], style={"position": "absolute", "bottom": "10px", "width": "80%"})
], style=SIDEBAR_STYLE)

# ==========================================
# 4. CONTEÚDO DAS PÁGINAS (ABAS)
# ==========================================

# Página 1: Quem sou eu
page_perfil = dbc.Container([
    html.H2("Sobre Mim", className="mb-4 text-dark fw-bold"),
    dbc.Card(dbc.CardBody([
        html.H4("João Marcelo Diniz Vespa", className="text-primary fw-bold"),
        html.H6("Estudante de Engenharia de Software | Desenvolvedor Fullstack", className="text-muted mb-4"),
        html.P(
            "Sou estudante de Engenharia de Software na FIAP (4º semestre), com forte foco em desenvolvimento de software, "
            "tecnologia e inovação. Minha trajetória acadêmica abrange Java, Python, Front-End (React.js, Node.js), "
            "Web Development, Data Science, Banco de Dados e metodologias ágeis.", style={"fontSize": "16px", "lineHeight": "1.7"}
        ),
        html.P(
            "Destaco também minha vivência internacional no Canadá (2 meses de intercâmbio), que fortaleceu minha fluência no inglês "
            "e aprimorou minha comunicação e adaptabilidade em ambientes multiculturais. Tenho uma visão orientada a negócios e busco sempre "
            "aplicar a tecnologia para a resolução de problemas complexos.", style={"fontSize": "16px", "lineHeight": "1.7"}
        )
    ]), className="shadow-sm border-0 rounded-3 p-3")
], fluid=True)

# Página 2 e 3 simplificadas para exemplo
page_qualificacoes = dbc.Container([
    html.H2("Formação Acadêmica", className="mb-4 text-dark fw-bold"),
    dbc.Row([
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5([html.I(className="fa-solid fa-university me-2 text-primary"), "FIAP"]),
            html.P("Engenharia de Software (2025 - 2028)", className="fw-bold"),
            html.P("Atualmente no 4º semestre, desenvolvendo projetos práticos em Back-end e Front-end.")
        ]), className="shadow-sm border-0 rounded-3 h-100"), md=6),
        
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5([html.I(className="fa-solid fa-plane-departure me-2 text-primary"), "Intercâmbio no Canadá"]),
            html.P("Imersão Cultural e Idioma (2 meses)", className="fw-bold"),
            html.P("Aprimoramento da língua inglesa, desenvolvimento pessoal e adaptabilidade.")
        ]), className="shadow-sm border-0 rounded-3 h-100"), md=6)
    ], className="mb-4"),
    dbc.Row([
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5([html.I(className="fa-solid fa-certificate me-2 text-primary"), "Certificações"]),
            html.Ul([
                html.Li("Inteligência Artificial e Computacional (FIAP NANO COURSE)"),
                html.Li("Começando em programação: Carreira e primeiros passos (ALURA)")
            ])
        ]), className="shadow-sm border-0 rounded-3"), md=12)
    ])
], fluid=True)

page_skills = dbc.Container([
    html.H2("Competências e Tecnologias", className="mb-4 text-dark fw-bold"),
    dbc.Row([
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5("Hard Skills", className="text-primary mb-3"),
            dbc.Badge("Java", color="secondary", className="me-2 mb-2 p-2"),
            dbc.Badge("Python", color="secondary", className="me-2 mb-2 p-2"),
            dbc.Badge("JavaScript", color="secondary", className="me-2 mb-2 p-2"),
            dbc.Badge("React.js", color="secondary", className="me-2 mb-2 p-2"),
            dbc.Badge("Node.js", color="secondary", className="me-2 mb-2 p-2"),
            dbc.Badge("Data Science", color="secondary", className="me-2 mb-2 p-2"),
            dbc.Badge("Inteligência Artificial", color="secondary", className="me-2 mb-2 p-2"),
            dbc.Badge("Git / GitHub", color="secondary", className="me-2 mb-2 p-2"),
            dbc.Badge("DataBase", color="secondary", className="me-2 mb-2 p-2"),
        ]), className="shadow-sm border-0 rounded-3 h-100"), md=6),
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5("Soft Skills & Idiomas", className="text-primary mb-3"),
            html.Ul([
                html.Li("Inglês (Fluente)"),
                html.Li("Português (Nativo)"),
                html.Li("Resolução de Problemas"),
                html.Li("Comunicação Multicultural")
            ])
        ]), className="shadow-sm border-0 rounded-3 h-100"), md=6)
    ])
], fluid=True)

# Página 4: Estudo de Mercado (COM FILTROS INTERATIVOS)
if not df.empty:
    page_estudo = dbc.Container([
        html.H2("Análise Estatística de Vagas de TI", className="mb-2 text-dark fw-bold"),
        html.P("Utilize os filtros abaixo para cruzar dados e extrair insights do mercado atual.", className="text-muted mb-4"),
        
        # Painel de Filtros
        dbc.Card(dbc.CardBody([
            dbc.Row([
                dbc.Col([
                    html.Label("Nicho de Mercado:", className="fw-bold"),
                    dcc.Dropdown(
                        id='filtro-nicho',
                        options=[{'label': i, 'value': i} for i in df['Nicho de Mercado'].unique()],
                        value=df['Nicho de Mercado'].unique().tolist(),
                        multi=True,
                        placeholder="Selecione os nichos..."
                    )
                ], md=4),
                dbc.Col([
                    html.Label("Modalidade de Trabalho:", className="fw-bold"),
                    dcc.Dropdown(
                        id='filtro-modalidade',
                        options=[{'label': i, 'value': i} for i in df['Modalidade'].unique()],
                        value=df['Modalidade'].unique().tolist(),
                        multi=True,
                        placeholder="Selecione a modalidade..."
                    )
                ], md=4),
                dbc.Col([
                    html.Label("Categoria de Cargo:", className="fw-bold"),
                    dcc.Dropdown(
                        id='filtro-cargo',
                        options=[{'label': i, 'value': i} for i in df['Categoria_Cargo'].unique()],
                        value=df['Categoria_Cargo'].unique().tolist(),
                        multi=True,
                        placeholder="Selecione o cargo..."
                    )
                ], md=4)
            ])
        ]), className="shadow-sm border-0 rounded-3 mb-4 bg-white"),
        
        # Grid de Gráficos (Serão atualizados pelo Callback)
        dbc.Row([
            dbc.Col(dbc.Card(dcc.Graph(id='grafico-barras'), className="shadow-sm border-0 mb-4"), md=6),
            dbc.Col(dbc.Card(dcc.Graph(id='grafico-pizza'), className="shadow-sm border-0 mb-4"), md=6),
        ]),
        dbc.Row([
            dbc.Col(dbc.Card(dcc.Graph(id='grafico-box-salario'), className="shadow-sm border-0 mb-4"), md=7),
            dbc.Col(dbc.Card(dcc.Graph(id='grafico-interesse'), className="shadow-sm border-0 mb-4"), md=5),
        ])
    ], fluid=True)
else:
    page_estudo = html.Div("Erro: Não foi possível carregar os dados de Acompanhamento_de_Vagas.xlsx")


# ==========================================
# 5. LAYOUT PRINCIPAL E ROTEAMENTO (MÚLTIPLAS PÁGINAS)
# ==========================================
content = html.Div(id="page-content", style=CONTENT_STYLE)

app.layout = html.Div([dcc.Location(id="url"), sidebar, content])

# Callback para navegação entre as abas via Menu Lateral
@app.callback(Output("page-content", "children"), [Input("url", "pathname")])
def render_page_content(pathname):
    if pathname == "/": return page_perfil
    elif pathname == "/qualificacoes": return page_qualificacoes
    elif pathname == "/skills": return page_skills
    elif pathname == "/estudo": return page_estudo
    return dbc.Container([
        html.H1("404: Not found", className="text-danger"),
        html.Hr(),
        html.P(f"A rota {pathname} não foi reconhecida.")
    ], className="p-5")

# ==========================================
# 6. CALLBACKS DOS GRÁFICOS (INTERATIVIDADE DA ABA 4)
# ==========================================
@app.callback(
    [Output('grafico-barras', 'figure'),
     Output('grafico-pizza', 'figure'),
     Output('grafico-box-salario', 'figure'),
     Output('grafico-interesse', 'figure')],
    [Input('filtro-nicho', 'value'),
     Input('filtro-modalidade', 'value'),
     Input('filtro-cargo', 'value')]
)
def update_graficos(nichos, modalidades, cargos):
    # Se os filtros estiverem vazios (usuário apagou tudo), mostra DataFrame vazio para não dar erro
    if not nichos or not modalidades or not cargos:
        df_filtered = pd.DataFrame(columns=df.columns)
    else:
        # Aplica os filtros escolhidos nos Dropdowns
        mask = (df['Nicho de Mercado'].isin(nichos)) & (df['Modalidade'].isin(modalidades)) & (df['Categoria_Cargo'].isin(cargos))
        df_filtered = df[mask]
        
    if df_filtered.empty:
        fig_vazia = px.bar(title="Sem dados para os filtros selecionados")
        return fig_vazia, fig_vazia, fig_vazia, fig_vazia

    # 1. Gráfico de Barras: Volume de vagas por Nicho
    fig1 = px.bar(
        df_filtered, x='Nicho de Mercado', color='Categoria_Cargo',
        title="Volume de Vagas por Nicho e Categoria",
        template='plotly_white', color_discrete_sequence=px.colors.qualitative.Pastel
    )
    
    # 2. Gráfico de Pizza: Modalidades
    fig2 = px.pie(
        df_filtered, names='Modalidade', title="Proporção de Modalidades",
        hole=0.4, template='plotly_white', color_discrete_sequence=px.colors.sequential.Teal
    )
    
    # 3. Gráfico Boxplot/Violin: Dispersão Salarial por Nicho
    df_salario = df_filtered.dropna(subset=['Valor do Salário (R$)'])
    if not df_salario.empty:
        fig3 = px.box(
            df_salario, x='Nicho de Mercado', y='Valor do Salário (R$)', color='Nicho de Mercado',
            title="Distribuição Salarial por Nicho", template='plotly_white'
        )
    else:
        fig3 = px.bar(title="Nenhum salário divulgado neste filtro")
        
    # 4. Gráfico de Barras Agrupado: Interesse x Nicho
    df_interesse = df_filtered.groupby(['Nicho de Mercado', 'Interessante pra mim?']).size().reset_index(name='Qtd')
    fig4 = px.bar(
        df_interesse, x='Nicho de Mercado', y='Qtd', color='Interessante pra mim?', barmode='group',
        title="Nível de Interesse por Nicho", template='plotly_white',
        color_discrete_map={'Sim': '#2ecc71', 'Não': '#e74c3c'}
    )
    
    # Ajustes estéticos finais
    for fig in [fig1, fig2, fig3, fig4]:
        fig.update_layout(margin=dict(l=20, r=20, t=50, b=20))

    return fig1, fig2, fig3, fig4

# ==========================================
# EXECUÇÃO DO APP
# ==========================================
if __name__ == '__main__':
    app.run(debug=True)