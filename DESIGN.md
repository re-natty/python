DESIGN.md — Analytics Dashboard Design System
Versão: 1.0
Tipo: Administrative Dashboard / Analytics UI
Referências: 2 imagens de dashboards administrativos
Idioma: Português
Status: Especificação visual baseada em análise das referências
Precisão: Valores de cores, dimensões e espaçamentos são estimativas visuais, salvo quando explicitamente identificados como características estruturais.
1. Overview — Visão geral da identidade visual

O Design System representa uma interface de administração e análise de dados (Analytics Dashboard), caracterizada por uma linguagem visual moderna, minimalista, modular e orientada à visualização de informações.

A identidade combina:

Interfaces predominantemente claras.
Superfícies brancas e cinza muito claro.
Rosa vibrante como cor de destaque.
Navegação lateral vertical.
Cards independentes para agrupamento de informações.
Gráficos de linhas, barras e indicadores circulares.
Tipografia sans-serif leve e geométrica.
Sombras suaves para separar superfícies.
Ícones minimalistas.
Grande quantidade de espaço em branco.
Características principais
Característica	Padrão identificado
Categoria	Admin Dashboard
Estilo	Modern Minimal / Flat UI
Estrutura	Sidebar + Header + Main Content
Navegação	Vertical
Organização	Cards modulares
Cor de destaque	Pink / Magenta
Background	Branco e cinza-claro
Superfícies	Branco
Profundidade	Sombras suaves
Tipografia	Sans-serif
Gráficos	Line, Bar, Donut
Densidade	Média
Border radius	Pequeno
Contraste	Moderado a alto
Direção visual

A interface deve transmitir:

Clareza na leitura de dados.
Organização administrativa.
Modernidade.
Simplicidade operacional.
Hierarquia visual consistente.
Facilidade de navegação.
Rapidez na identificação de métricas.

A cor rosa é o principal elemento de personalidade visual, enquanto o branco e o cinza mantêm o ambiente visual limpo.

2. Design Philosophy — Filosofia e linguagem visual
2.1. Princípios fundamentais
Minimalismo funcional

Os componentes devem apresentar apenas os elementos necessários para transmitir informação.

Evitar excesso de decoração, contornos pesados e elementos desnecessários.

Data-first interface

Os dados são o conteúdo principal da interface.

Números, gráficos, percentuais e indicadores devem ter prioridade visual sobre elementos decorativos.

Modularidade

A interface é construída a partir de componentes independentes:

Cards.
Widgets.
Gráficos.
Indicadores.
Navegação.
Listas.
Tabelas.

Cada módulo deve possuir estrutura visual consistente.

Contraste controlado

O rosa é utilizado para direcionar a atenção, não para preencher indiscriminadamente toda a interface.

O fundo permanece neutro e as superfícies claras.

Consistência

Componentes equivalentes devem manter:

Mesmo alinhamento.
Mesmo padrão de espaçamento.
Mesma hierarquia tipográfica.
Mesma linguagem de sombras.
Mesmos comportamentos de interação.
2.2. Variações presentes nas referências
Elemento	Referência 1	Referência 2
Background externo	Rosa vibrante	Branco/cinza
Sidebar	Azul-marinho	Rosa
Header	Branco	Branco
Área principal	Cinza-claro	Branco
Cards	Brancos	Brancos
Destaques	Rosa	Rosa e cores auxiliares
Gráficos	Rosa	Rosa, azul, verde e roxo
Organização	Dashboard compacto	Dashboard analítico mais denso

Regra: utilizar a referência 2 como padrão estrutural para dashboards analíticos e a referência 1 como referência complementar para o uso de rosa, contraste, indicadores e composição de cards.

3. Layout & Composition — Estrutura e composição
3.1. Estrutura principal

O layout predominante é composto por três regiões:

Sidebar vertical.
Header horizontal.
Main Content.

Estrutura conceitual:

text
┌──────────────────────────────────────────────────────┐
│ SIDEBAR │ HEADER                                     │
│         ├────────────────────────────────────────────│
│         │                                            │
│         │ MAIN CONTENT                               │
│         │                                            │
│         │ ┌──────────┐ ┌──────────┐ ┌─────────────┐ │
│         │ │ KPI CARD │ │ KPI CARD │ │ KPI CARD    │ │
│         │ └──────────┘ └──────────┘ └─────────────┘ │
│         │                                            │
│         │ ┌─────────────────────┐ ┌───────────────┐ │
│         │ │ ANALYTICS CHART     │ │ DONUT CHART   │ │
│         │ └─────────────────────┘ └───────────────┘ │
│         │                                            │
│         │ ┌─────────────────────┐ ┌───────────────┐ │
│         │ │ ACTIVITY / TABLE    │ │ RECENT DATA   │ │
│         │ └─────────────────────┘ └───────────────┘ │
│         └────────────────────────────────────────────│
└──────────────────────────────────────────────────────┘

3.2. Sidebar

Características observadas:

Posicionamento à esquerda.
Orientação vertical.
Ocupa toda a altura disponível.
Ícones organizados em coluna.
Fundo sólido.
Itens distribuídos verticalmente.
Item ativo destacado em rosa ou por contraste de superfície.

Dimensão recomendada:

Propriedade	Valor
Width desktop	64–80px
Width expanded	220–250px
Height	100vh
Icon size	16–20px
Item height	44–52px
Horizontal alignment	Center

A versão compacta utiliza somente ícones. A versão expandida pode apresentar ícones e rótulos.

3.3. Header

O header é horizontal e utiliza fundo branco.

Elementos identificados:

Menu hamburger.
Área de identificação ou título.
Campo ou ícone de pesquisa.
Avatar do usuário.
Elementos auxiliares de navegação.

Dimensões recomendadas:

Propriedade	Valor
Height	64–76px
Padding horizontal	20–28px
Background	#FFFFFF
Bottom border	#EEEEF1
Avatar	28–36px
3.4. Main Content

A área principal deve utilizar fundo neutro.

Características:

Conteúdo alinhado em grid.
Cards independentes.
Espaçamento consistente.
Distribuição por importância dos dados.
Possibilidade de diferentes larguras de widgets.

Recomendação:

css
.main-content {
  flex: 1;
  min-width: 0;
  padding: 24px;
  background: var(--color-background);
}

3.5. Hierarquia espacial

A ordem recomendada:

KPIs principais.
Gráficos e indicadores.
Informações secundárias.
Atividades recentes.
Tabelas detalhadas.

Essa organização reproduz a hierarquia de leitura das referências.

4. Grid System — Sistema de grid
4.1. Grid principal

A composição utiliza uma estrutura modular baseada em colunas.

Recomendação para desktop:

12 colunas.
Gutter de 16–24px.
Margens internas de 24px.
Cards com alturas consistentes dentro de cada linha.
Larguras flexíveis.
4.2. Distribuição recomendada
Componente	Grid
KPI principal	3 colunas
KPI secundário	3 colunas
Gráfico principal	8 colunas
Gráfico complementar	4 colunas
Tabela	8 colunas
Atividades	4 colunas
Card de largura total	12 colunas
4.3. CSS
css
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  gap: 20px;
}

.card-kpi {
  grid-column: span 3;
}

.card-chart-main {
  grid-column: span 8;
}

.card-chart-secondary {
  grid-column: span 4;
}

4.4. Alinhamento
Alinhar cards pelas bordas superiores.
Manter títulos na mesma linha de referência.
Utilizar espaçamento uniforme entre módulos.
Evitar larguras arbitrárias.
Utilizar min-width: 0 em elementos de grid para evitar overflow.
5. Color Palette — Paleta de cores

Os valores abaixo são estimativas visuais das imagens.

5.1. Cores principais
Token	HEX estimado	Função
Primary	#F65396	Cor de destaque
Primary Light	#FF79AD	Destaques suaves
Primary Dark	#D9367B	Hover e contraste
Secondary	#111F29	Sidebar escura
Secondary Light	#263744	Variação escura
Background	#F3F4F6	Fundo da aplicação
Surface	#FFFFFF	Cards e header
Surface Alt	#F8F8FA	Superfícies secundárias
Text Primary	#202126	Títulos e números
Text Secondary	#777B83	Textos auxiliares
Muted	#A7A9AF	Informações discretas
Border	#E6E7EB	Contornos
Divider	#EEEEF1	Separadores
5.2. Cores semânticas

A segunda referência apresenta indicadores coloridos para diferentes categorias.

Token	HEX estimado	Aplicação
Success	#48B98A	Indicadores positivos
Warning	#F0B84A	Alertas e métricas intermediárias
Error	#E66C78	Erros e resultados negativos
Info	#4A8FE7	Informações e gráficos
Purple	#9874D8	Categorias auxiliares
Chart Blue	#188FDB	Séries de gráficos
Chart Pink	#F65396	Série principal
5.3. Cores por função
Primary

O rosa deve ser utilizado em:

Botões principais.
Item ativo da sidebar.
Gráficos.
Indicadores percentuais.
Barras de progresso.
Badges.
Elementos de destaque.
Secondary

O azul-marinho é uma variação visual de navegação escura.

Não deve competir com o rosa.

Background

O fundo deve permanecer branco ou cinza muito claro.

Surface

Cards, containers e elementos de conteúdo devem utilizar branco.

Text

Utilizar cinza-escuro para títulos e números, cinza médio para descrições.

5.4. Background externo

A primeira referência apresenta um fundo externo rosa vibrante, estimado em:

css
--color-canvas-pink: #F95699;


Essa cor é uma característica de apresentação da primeira composição, não uma exigência para o background interno de todas as páginas.

5.5. Regras de contraste
Texto principal deve apresentar contraste elevado.
Rosa vibrante deve ser usado preferencialmente em elementos de destaque.
Textos pequenos não devem utilizar rosa claro como única cor.
Estados semânticos devem possuir identificação textual ou visual adicional.
Não comunicar status somente pela cor.
6. Typography — Sistema tipográfico
6.1. Família tipográfica

A tipografia aparenta ser uma sans-serif moderna, leve e geométrica.

A família original não pode ser confirmada somente pelas imagens.

Fontes recomendadas:

Inter.
Roboto.
Lato.
Open Sans.

Fonte preferencial de implementação: Inter.

Ela oferece boa legibilidade para interfaces administrativas e dados numéricos.

6.2. Características observadas
Títulos com peso leve ou regular.
Números grandes com boa legibilidade.
Labels pequenos.
Textos auxiliares em cinza.
Pouco uso de negrito pesado.
Hierarquia baseada principalmente em tamanho e contraste.
6.3. Escala tipográfica
Estilo	Font size	Weight	Line height
Display	36px	300	1.15
H1	30px	400	1.2
H2	24px	400	1.3
H3	20px	400	1.35
H4	16px	500	1.4
Body Large	16px	400	1.5
Body	14px	400	1.5
Body Small	12px	400	1.45
Caption	10px	400	1.4
Label	11px	500	1.4
Button	13px	500	1.4
Overline	10px	500	1.4

Os valores são uma escala recomendada a partir da proporção observada.

6.4. Regras tipográficas
Preferir pesos entre 300 e 500.
Utilizar 600 somente para informações que exigem ênfase.
Evitar títulos excessivamente pesados.
Utilizar números tabulares em tabelas e métricas.
Evitar textos auxiliares abaixo de 10px.
Manter consistência entre títulos de cards.

CSS:

css
:root {
  --font-family-primary: 'Inter', Arial, sans-serif;

  --font-size-xs: 10px;
  --font-size-sm: 12px;
  --font-size-base: 14px;
  --font-size-lg: 16px;
  --font-size-xl: 20px;
  --font-size-2xl: 24px;
  --font-size-3xl: 30px;
  --font-size-display: 36px;
}

7. Spacing & Sizing — Espaçamentos e dimensões
7.1. Escala de espaçamento

A escala recomendada utiliza múltiplos de 4px.

Token	Valor	Uso
spacing-1	4px	Ajustes pequenos
spacing-2	8px	Ícones e labels
spacing-3	12px	Elementos internos
spacing-4	16px	Padding compacto
spacing-5	20px	Gaps entre cards
spacing-6	24px	Padding principal
spacing-8	32px	Separação de seções
spacing-10	40px	Separação ampla
spacing-12	48px	Grandes agrupamentos
spacing-16	64px	Distâncias estruturais
7.2. Dimensões recomendadas
Elemento	Dimensão estimada/recomendada
Sidebar compacta	64–80px
Header	64–76px
Card KPI	130–180px de altura
Card de gráfico	240–320px de altura
Card secundário	150–220px de altura
Ícone de navegação	16–20px
Avatar	28–36px
Padding de card	16–24px

Essas medidas são parâmetros de implementação, não medições exatas dos arquivos originais.

7.3. CSS Variables
css
:root {
  --spacing-1: 4px;
  --spacing-2: 8px;
  --spacing-3: 12px;
  --spacing-4: 16px;
  --spacing-5: 20px;
  --spacing-6: 24px;
  --spacing-8: 32px;
  --spacing-10: 40px;
  --spacing-12: 48px;
  --spacing-16: 64px;
}

8. Shapes & Geometry — Formas e geometria

A linguagem geométrica é simples e funcional.

Características:

Cards retangulares.
Cantos discretamente arredondados.
Indicadores circulares.
Barras horizontais e verticais.
Gráficos com linhas curvas.
Elementos de navegação compactos.
Ausência de ornamentos complexos.
8.1. Cards

Os cards devem ser retangulares, com fundo branco e sombra suave.

Evitar cartões excessivamente arredondados.

8.2. Indicadores circulares

A primeira referência apresenta um indicador circular de progresso.

Características:

Círculo central cinza muito claro.
Arco rosa.
Percentual central.
Espessura moderada.
Extremidades arredondadas.
8.3. Gráficos
Barras retangulares.
Linhas suaves.
Áreas preenchidas com transparência.
Segmentos circulares para gráficos donut.
Uso de cores semânticas.
8.4. Elementos decorativos

O círculo rosa isolado da primeira referência é um destaque pontual.

Não deve ser transformado em elemento decorativo recorrente sem função.

9. Borders & Radius — Bordas e arredondamentos

A interface utiliza bordas discretas.

Token	Valor recomendado	Aplicação
radius-none	0px	Divisores
radius-sm	2px	Controles compactos
radius-md	4px	Cards
radius-lg	6px	Containers
radius-xl	8px	Elementos especiais
radius-full	999px	Avatares e indicadores circulares
9.1. Borders
css
:root {
  --border-width: 1px;
  --border-color: #E6E7EB;
  --border-subtle: #EEEEF1;

  --radius-sm: 2px;
  --radius-md: 4px;
  --radius-lg: 6px;
  --radius-xl: 8px;
  --radius-full: 999px;
}

9.2. Regras
Priorizar bordas de 1px.
Evitar contornos escuros em todos os cards.
Utilizar sombras como principal mecanismo de separação quando apropriado.
Manter o mesmo radius em componentes equivalentes.
10. Shadows & Effects — Sombras e efeitos

As duas referências apresentam cards com profundidade discreta.

A primeira imagem possui sombras mais perceptíveis, enquanto a segunda utiliza uma composição mais leve.

10.1. Shadow tokens
Token	Valor CSS	Aplicação
shadow-xs	0 1px 2px rgba(0,0,0,.05)	Elementos pequenos
shadow-sm	0 2px 4px rgba(0,0,0,.08)	Cards
shadow-md	0 3px 8px rgba(0,0,0,.10)	Cards destacados
shadow-lg	0 6px 14px rgba(0,0,0,.12)	Overlays
10.2. CSS
css
:root {
  --shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.05);
  --shadow-sm: 0 2px 4px rgba(0, 0, 0, 0.08);
  --shadow-md: 0 3px 8px rgba(0, 0, 0, 0.10);
  --shadow-lg: 0 6px 14px rgba(0, 0, 0, 0.12);
}

10.3. Regras de profundidade
Cards normais: shadow-sm.
Cards em destaque: shadow-md.
Dropdowns e overlays: shadow-lg.
Evitar sombras muito escuras.
Não utilizar glassmorphism como padrão.
Não utilizar blur decorativo excessivo.
Não utilizar gradientes como substituição da paleta sólida.
11. Icons & Imagery — Ícones e imagens
11.1. Estilo dos ícones

Os ícones observados possuem aparência minimalista e funcional.

Características:

Pequenos.
Monocromáticos.
Silhuetas simples ou traços discretos.
Fácil reconhecimento.
Alinhamento centralizado.
11.2. Biblioteca recomendada

Preferência:

Lucide Icons.
Font Awesome, somente quando necessário para reproduzir ícones sólidos.
Material Symbols, como alternativa.

A biblioteca escolhida deve ser consistente em toda a aplicação.

11.3. Tamanhos
Contexto	Tamanho
Sidebar	18px
Header	16px
Ações	16px
Cards	16–20px
Botões	14–16px
11.4. Imagens

A identidade visual é predominantemente baseada em componentes e gráficos, não em fotografia.

Avatares devem utilizar recortes circulares.

Imagens decorativas não devem competir com dados e indicadores.

11.5. Gráficos

Gráficos devem possuir:

Fundo branco.
Eixos discretos.
Labels pequenos.
Linhas finas.
Cores de destaque controladas.
Áreas transparentes.
Legendas compactas.

Tipos identificados:

Line Chart.
Bar Chart.
Donut Chart.
Circular Progress.
Progress Bar.
12. Components — Componentes e suas variações
12.1. Header

Estrutura:

Container horizontal.
Fundo branco.
Altura consistente.
Elementos de navegação e perfil.

Estilo:

Altura: 64–76px.
Padding: 20–28px.
Borda inferior discreta.
Sem sombras pesadas.
12.2. Sidebar

Estrutura:

Coluna vertical.
Ícones de navegação.
Estado ativo.
Fundo sólido.

Variações identificadas:

Sidebar rosa.
Sidebar azul-marinho.

Estados:

Estado	Aparência
Default	Ícone neutro
Hover	Fundo suavemente destacado
Active	Destaque rosa ou superfície contrastante
Disabled	Opacidade reduzida
12.3. KPI Card

É um dos componentes mais importantes.

Estrutura:

text
┌─────────────────────────────┐
│ LABEL                       │
│                             │
│ 20.192,00                   │
│                             │
│ Informação secundária       │
│ Indicador de variação       │
└─────────────────────────────┘


Características:

Fundo branco.
Sombra suave.
Número principal destacado.
Label pequeno.
Informação auxiliar em cinza.
Indicador colorido opcional.
12.4. Analytics Chart Card

Estrutura:

Título.
Legenda.
Área de visualização.
Eixos.
Séries de dados.

Estilo:

Fundo branco.
Linhas de grade discretas.
Rosa como série principal.
Cores secundárias para comparação.
Labels compactos.
12.5. Donut Chart

Estrutura:

Gráfico circular.
Segmentos coloridos.
Centro branco.
Percentuais ou legendas próximos.

A segunda referência utiliza gráficos circulares com rosa, azul e cores auxiliares.

12.6. Circular Progress

Estrutura:

Fundo circular neutro.
Progresso rosa.
Valor central.
Possibilidade de texto auxiliar.
12.7. Bar Chart

Estrutura:

Barras verticais.
Distribuição horizontal.
Espaçamento uniforme.
Rosa como cor de destaque.
12.8. Progress Bar

Estrutura:

Trilha neutra.
Preenchimento colorido.
Altura pequena.
Cantos discretamente arredondados.
12.9. Activity List

A segunda referência apresenta áreas de atividades e registros recentes.

Características:

Lista vertical.
Ícone ou avatar.
Texto principal.
Informação secundária.
Data ou horário.
Separação discreta entre itens.
12.10. Table

A tabela deve seguir a linguagem da interface.

Fundo branco.
Cabeçalho discreto.
Texto compacto.
Linhas de separação claras.
Espaçamento horizontal adequado.
Alinhamento numérico consistente.
12.11. Calendar Widget

A primeira referência apresenta um calendário compacto.

Características:

Cabeçalho rosa.
Dias da semana em texto branco.
Células claras.
Dia selecionado com fundo contrastante.
Tipografia pequena.
Grade organizada.
12.12. Buttons

Os botões não estão suficientemente detalhados nas imagens para determinar todas as variantes originais.

Recomendação:

Primary Button

Fundo rosa.
Texto branco.
Altura de 36–40px.
Radius de 4px.

Secondary Button

Fundo branco.
Borda cinza clara.
Texto escuro.

Ghost Button

Fundo transparente.
Texto cinza-escuro.
12.13. Inputs e Selects

Não há evidência visual suficiente para determinar seus estilos originais.

Recomendação compatível:

Fundo branco.
Borda de 1px.
Altura de 36–40px.
Radius de 4px.
Focus em rosa.
Texto de 13–14px.
12.14. Badges

Utilizar badges compactos.

Rosa para destaque.
Verde para sucesso.
Amarelo para atenção.
Vermelho para erro.
Azul para informação.
12.15. Componentes não identificados

Não foram identificados visualmente modais, accordions, paginação, tooltips detalhados ou formulários completos.

Esses componentes devem seguir os padrões de cards, cores, tipografia, bordas e sombras documentados neste arquivo, sem presumir que seus estilos originais foram observados.

13. Responsive Behavior — Responsividade

As referências mostram dashboards em imagens estáticas e não permitem determinar breakpoints originais.

Portanto, os seguintes comportamentos são recomendações de implementação.

13.1. Desktop — 1200px ou mais
Sidebar fixa ou persistente.
Header horizontal.
Grid de 12 colunas.
Três ou quatro KPIs por linha.
Gráficos lado a lado.
Tabelas com largura disponível.
13.2. Tablet — 768px a 1199px
Sidebar compacta.
Grid de 6 colunas.
KPIs reorganizados em duas colunas.
Gráficos em duas colunas quando houver espaço.
Redução de paddings.
Tabelas com scroll horizontal quando necessário.
13.3. Mobile — abaixo de 768px
Sidebar substituída por navegação compacta ou drawer.
Header reduzido.
Grid de uma coluna.
KPIs empilhados.
Gráficos ocupando a largura total.
Tabelas com scroll horizontal.
Redução de espaços externos.
Controles com área de toque adequada.
13.4. Breakpoints recomendados
Token	Breakpoint
Mobile	480px
Tablet	768px
Desktop	1024px
Wide	1280px
Large	1440px
13.5. CSS
css
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  gap: 20px;
}

@media (max-width: 1199px) {
  .dashboard-grid {
    grid-template-columns: repeat(6, minmax(0, 1fr));
  }
}

@media (max-width: 767px) {
  .dashboard-grid {
    grid-template-columns: minmax(0, 1fr);
    gap: 16px;
  }

  .sidebar {
    display: none;
  }

  .main-content {
    padding: 16px;
  }
}

14. Design Tokens — Tokens completos

Abaixo está a implementação centralizada dos tokens.

css
:root {
  /* =================================
     COLORS
  ================================= */

  --color-primary: #F65396;
  --color-primary-light: #FF79AD;
  --color-primary-dark: #D9367B;

  --color-secondary: #111F29;
  --color-secondary-light: #263744;

  --color-background: #F3F4F6;
  --color-surface: #FFFFFF;
  --color-surface-alt: #F8F8FA;

  --color-canvas-pink: #F95699;

  --color-text-primary: #202126;
  --color-text-secondary: #777B83;
  --color-text-muted: #A7A9AF;

  --color-border: #E6E7EB;
  --color-divider: #EEEEF1;

  --color-success: #48B98A;
  --color-warning: #F0B84A;
  --color-error: #E66C78;
  --color-info: #4A8FE7;

  --color-chart-blue: #188FDB;
  --color-chart-purple: #9874D8;
  --color-chart-pink: #F65396;

  /* =================================
     TYPOGRAPHY
  ================================= */

  --font-family-primary: 'Inter', Arial, sans-serif;

  --font-size-xs: 10px;
  --font-size-sm: 12px;
  --font-size-base: 14px;
  --font-size-lg: 16px;
  --font-size-xl: 20px;
  --font-size-2xl: 24px;
  --font-size-3xl: 30px;
  --font-size-display: 36px;

  --font-weight-light: 300;
  --font-weight-regular: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;

  --line-height-tight: 1.2;
  --line-height-normal: 1.5;
  --line-height-relaxed: 1.6;

  /* =================================
     SPACING
  ================================= */

  --spacing-1: 4px;
  --spacing-2: 8px;
  --spacing-3: 12px;
  --spacing-4: 16px;
  --spacing-5: 20px;
  --spacing-6: 24px;
  --spacing-8: 32px;
  --spacing-10: 40px;
  --spacing-12: 48px;
  --spacing-16: 64px;

  /* =================================
     SIZING
  ================================= */

  --sidebar-width: 72px;
  --sidebar-width-expanded: 240px;
  --header-height: 68px;

  --card-min-height: 140px;
  --chart-min-height: 260px;

  --icon-size-sm: 14px;
  --icon-size-md: 18px;
  --icon-size-lg: 20px;

  /* =================================
     BORDER RADIUS
  ================================= */

  --radius-none: 0px;
  --radius-sm: 2px;
  --radius-md: 4px;
  --radius-lg: 6px;
  --radius-xl: 8px;
  --radius-full: 999px;

  /* =================================
     BORDERS
  ================================= */

  --border-width: 1px;
  --border-color: #E6E7EB;
  --border-subtle: #EEEEF1;

  /* =================================
     SHADOWS
  ================================= */

  --shadow-xs:
    0 1px 2px rgba(0, 0, 0, 0.05);

  --shadow-sm:
    0 2px 4px rgba(0, 0, 0, 0.08);

  --shadow-md:
    0 3px 8px rgba(0, 0, 0, 0.10);

  --shadow-lg:
    0 6px 14px rgba(0, 0, 0, 0.12);

  /* =================================
     OPACITY
  ================================= */

  --opacity-disabled: 0.45;
  --opacity-muted: 0.65;
  --opacity-hover: 0.85;
  --opacity-overlay: 0.40;

  /* =================================
     Z-INDEX
  ================================= */

  --z-base: 1;
  --z-dropdown: 100;
  --z-sticky: 200;
  --z-sidebar: 300;
  --z-header: 400;
  --z-overlay: 500;
  --z-modal: 600;
  --z-tooltip: 700;

  /* =================================
     GRID
  ================================= */

  --grid-columns: 12;
  --grid-gap: 20px;
  --grid-margin: 24px;

  /* =================================
     BREAKPOINTS
  ================================= */

  --breakpoint-mobile: 480px;
  --breakpoint-tablet: 768px;
  --breakpoint-desktop: 1024px;
  --breakpoint-wide: 1280px;
  --breakpoint-large: 1440px;
}

14.1. Exemplo de card padrão
css
.dashboard-card {
  background: var(--color-surface);
  border: var(--border-width) solid
    var(--color-border);

  border-radius: var(--radius-md);

  padding: var(--spacing-6);

  box-shadow: var(--shadow-sm);

  min-width: 0;
}

.dashboard-card__title {
  font-family: var(--font-family-primary);
  font-size: var(--font-size-base);
  font-weight: var(--font-weight-medium);
  color: var(--color-text-primary);
}

.dashboard-card__value {
  font-size: var(--font-size-3xl);
  font-weight: var(--font-weight-light);
  color: var(--color-text-primary);
}

.dashboard-card__description {
  font-size: var(--font-size-xs);
  color: var(--color-text-secondary);
}

14.2. Exemplo de botão primário
css
.button-primary {
  background: var(--color-primary);
  color: #FFFFFF;

  border: 1px solid var(--color-primary);
  border-radius: var(--radius-md);

  min-height: 38px;
  padding: 0 16px;

  font-family: var(--font-family-primary);
  font-size: var(--font-size-base);
  font-weight: var(--font-weight-medium);

  cursor: pointer;
}

.button-primary:hover {
  background: var(--color-primary-dark);
}

15. UI Guidelines — Diretrizes de implementação
15.1. Estrutura da aplicação

A aplicação deve utilizar uma estrutura modular.

text
src/
├── components/
│   ├── layout/
│   │   ├── Header
│   │   ├── Sidebar
│   │   └── MainContent
│   │
│   ├── cards/
│   │   ├── KPICard
│   │   ├── ChartCard
│   │   └── SummaryCard
│   │
│   ├── charts/
│   │   ├── LineChart
│   │   ├── BarChart
│   │   ├── DonutChart
│   │   └── CircularProgress
│   │
│   ├── data/
│   │   ├── ActivityList
│   │   ├── DataTable
│   │   └── Calendar
│   │
│   └── ui/
│       ├── Button
│       ├── Badge
│       ├── Input
│       └── Avatar
│
├── pages/
│   └── Dashboard
│
├── styles/
│   ├── tokens.css
│   ├── global.css
│   └── components.css
│
└── assets/

15.2. Regras de implementação
Utilizar CSS Variables para todos os tokens.
Não repetir valores de cores arbitrariamente.
Utilizar o mesmo sistema de tipografia em todas as páginas.
Reutilizar componentes.
Manter os cards visualmente consistentes.
Utilizar grid para organizar os widgets.
Separar dados de apresentação.
Utilizar ícones da mesma biblioteca.
Manter responsividade.
Priorizar legibilidade dos dados.
15.3. Gráficos

Gráficos devem seguir uma identidade visual única.

Utilizar linhas finas.
Manter labels discretos.
Evitar fundos escuros.
Utilizar rosa para a série principal.
Utilizar azul, verde e roxo para séries complementares.
Manter as legendas compactas.
15.4. Navegação

A navegação deve ser simples e previsível.

Sidebar persistente no desktop.
Item ativo claramente identificado.
Ícones alinhados.
Header com informações de usuário.
Navegação compacta em telas menores.
15.5. Acessibilidade

As imagens não permitem identificar todos os estados acessíveis, portanto estas são recomendações de implementação:

Contraste textual adequado.
Estados de foco visíveis.
Navegação por teclado.
Labels associados aos campos.
Descrições acessíveis para gráficos.
Não depender exclusivamente de cores para representar estados.
16. Do's and Don'ts — Boas práticas e restrições
DO — Fazer
Utilizar rosa como cor principal de destaque.
Manter fundos claros.
Utilizar cards brancos.
Aplicar sombras discretas.
Utilizar tipografia leve.
Priorizar números e indicadores.
Manter alinhamentos consistentes.
Utilizar grid modular.
Manter espaçamento baseado em múltiplos de 4px.
Utilizar gráficos minimalistas.
Reutilizar os tokens.
Preservar a estrutura sidebar + header + content.
Utilizar cores semânticas para indicadores.
DON'T — Não fazer
Não utilizar fundos escuros em toda a aplicação.
Não transformar todos os elementos em rosa.
Não utilizar gradientes exagerados.
Não utilizar sombras pesadas.
Não utilizar cards com arredondamento excessivo.
Não misturar bibliotecas de ícones visualmente incompatíveis.
Não utilizar fontes decorativas.
Não utilizar títulos excessivamente pesados.
Não utilizar bordas escuras em todos os componentes.
Não criar espaçamentos aleatórios.
Não misturar diferentes estilos de cards.
Não utilizar animações excessivas.
Não comprometer a leitura dos dados com elementos decorativos.
Não substituir a identidade visual por um template genérico de dashboard.
17. AI Implementation Instructions — Instruções para agentes de IA

Esta seção define as regras obrigatórias para agentes de IA, desenvolvedores e sistemas automatizados que utilizarem este Design System.

17.1. Fonte de verdade

O arquivo DESIGN.md é a principal referência visual do projeto.

Toda implementação de interface deve respeitar as regras e especificações documentadas neste arquivo.

17.2. Tokens obrigatórios

Cores, tipografia, espaçamentos, bordas, sombras, dimensões e demais propriedades visuais devem reutilizar os tokens definidos.

Não criar valores independentes quando já existir um token equivalente.

17.3. Novos componentes

Novos componentes devem seguir a mesma linguagem visual dos componentes existentes.

Devem preservar:

Minimalismo.
Superfícies claras.
Rosa como destaque.
Tipografia sans-serif.
Sombras suaves.
Bordas discretas.
Organização modular.
17.4. Consistência entre páginas

Todas as páginas devem compartilhar:

Mesma sidebar.
Mesmo padrão de header.
Mesma escala tipográfica.
Mesmo sistema de espaçamento.
Mesmas cores semânticas.
Mesmos estilos de cards.
Mesma linguagem de ícones.
17.5. Ausência de especificação

Quando uma propriedade não estiver especificada:

Identificar o componente visualmente mais semelhante.
Reutilizar seus tokens.
Preservar a hierarquia existente.
Seguir a composição predominante.
Evitar introduzir novos padrões sem necessidade.
17.6. Não substituir a identidade visual

Não substituir arbitrariamente este Design System por padrões genéricos de:

Bootstrap.
Material UI.
Ant Design.
Tailwind UI.
Templates administrativos prontos.
Bibliotecas de componentes com identidade visual própria.

Essas tecnologias podem ser utilizadas como infraestrutura, mas os estilos devem ser adaptados para reproduzir a identidade documentada.

17.7. Fidelidade visual

Ao implementar novas telas, o agente deve:

Preservar a hierarquia de informações.
Respeitar a proporção dos cards.
Manter os alinhamentos.
Utilizar a paleta definida.
Reproduzir a estrutura de navegação.
Manter a consistência de componentes.
Evitar alterações estéticas arbitrárias.
17.8. Prioridade das regras

Em caso de conflito entre estilos, seguir esta ordem:

Identidade visual observada nas referências.
Tokens definidos neste arquivo.
Componentes existentes no projeto.
Regras gerais de implementação.
Convenções padrão do framework.
17.9. Critério de aprovação

Uma implementação estará visualmente alinhada ao Design System quando:

A estrutura geral reproduzir a linguagem dos dashboards.
As cores estiverem dentro da paleta definida.
Os cards apresentarem consistência.
A navegação mantiver o padrão visual.
Os gráficos respeitarem a identidade cromática.
A tipografia preservar a hierarquia.
O espaçamento seguir a escala.
Não houver componentes visualmente incompatíveis.
18. Confidence & Source Notes — Precisão da análise

Para evitar que estimativas sejam interpretadas como especificações originais, as informações foram classificadas conforme sua evidência.

Item	Confiança	Justificativa
Sidebar vertical	Alta	Presente nas duas referências
Header horizontal	Alta	Presente nas duas referências
Cards brancos	Alta	Padrão recorrente
Rosa como destaque	Alta	Presente nas duas referências
Gráficos analíticos	Alta	Elementos claramente visíveis
Fundo claro interno	Alta	Padrão recorrente
Tipografia sans-serif	Alta	Aparência visual
Sidebar azul-marinho ou rosa	Alta	Variações visíveis
Inter como fonte original	Baixa	Família original não identificável
HEX exato das cores	Média/baixa	Estimativas visuais
Radius exato	Média/baixa	Estimativa visual
Sombras exatas	Média/baixa	Estimativa visual
Breakpoints originais	Não identificado	Imagens estáticas
Estados interativos	Baixa	Não há demonstração de interação
Componentes de formulário	Não identificado	Não aparecem suficientemente nas referências
Observações finais

Este documento diferencia três categorias:

Observado: características diretamente visíveis nas imagens.
Estimado: valores aproximados derivados da aparência visual.
Recomendado: decisões técnicas propostas para permitir uma implementação consistente e reutilizável.

Os breakpoints, os estados de interação e alguns componentes foram definidos como recomendações, não como características comprovadas das imagens.

Fim do Design System — DESIGN.md

Versão 1.0 | Analytics Dashboard UI