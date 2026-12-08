# Design System

> **Base de análise:** três referências visuais fornecidas pelo usuário: (1) dashboard administrativo/analytics em fundo rosa-claro; (2) prancha de UI Kit com tipografia, paleta, botões, campos, busca, sliders e ícones; (3) tela de login **Bistrô NeoGourmet** em layout dividido com card de autenticação à esquerda e destaque + preview do painel à direita.
>
> **Como interpretar este documento:** valores explicitamente legíveis na prancha são tratados como observados. Medidas, cores adicionais e comportamentos deduzidos das imagens são estimativas visuais, não especificações originais. As imagens têm resolução limitada, portanto dimensões em pixels devem ser usadas como ponto de partida e validadas em arquivos-fonte.

## 1. Overview

As referências mostram uma linguagem visual digital leve, contemporânea e amigável, com forte presença de rosa/magenta, superfícies claras, cantos arredondados e componentes de baixa densidade visual.

A primeira referência organiza um painel administrativo em uma aplicação desktop: sidebar vertical, barra superior, área de métricas, gráficos, cards coloridos, feed de atividades e tabela. A segunda referência é uma prancha de UI Kit: declara a família tipográfica **Urbanist**, exibe três cores nomeadas por seus HEX e documenta estados de botões, campos, busca, sliders e ícones. A terceira referência aplica essa mesma identidade à entrada do produto (**Tela de Login Bistrô NeoGourmet**), combinando um card branco elevado em formato arredondado com campos pill, CTA em gradiente magenta, login social e um painel lateral de boas-vindas com preview inclinado do dashboard.

### Leitura conjunta

- **Padrões que podem ser compartilhados:** acento rosa/magenta, superfícies claras, uso de roxo como cor complementar, componentes arredondados, tipografia sem serifa, ícones compactos e hierarquia baseada em títulos curtos e dados.
- **Características próprias do dashboard:** sidebar escura/roxa, gráficos, cards de KPI com gradientes, tabela densa e fundo externo rosa muito claro.
- **Características próprias do UI Kit:** Urbanist identificada nominalmente, paleta com HEX explícitos, matriz de estados e exemplos de controles.
- **Características próprias da tela de login:** layout dividido em duas colunas sobre fundo ambiental rosado/desfocado, campos em formato pill com ícones internos, botão primário em largura total com gradiente magenta e mini preview inclinado do painel à direita.
- **Ressalva:** as imagens não provam que o dashboard foi construído exatamente com o UI Kit apresentado. A relação entre elas é plausível, mas não confirmada.

**Confiança geral:** média. Alta para os elementos legíveis do UI Kit; média para os padrões de composição; baixa a média para medidas e cores inferidas do dashboard.

## 2. Design Principles

1. **Clareza primeiro:** priorizar leitura rápida de métricas, rótulos curtos e agrupamento por cartões.
2. **Acento cromático controlado:** reservar magenta/rosa para ações primárias, seleção, foco e destaques.
3. **Superfícies suaves:** usar fundos claros e contrastes moderados entre página, cartões e controles.
4. **Componentes arredondados:** adotar raios perceptíveis em botões, inputs, cards e contêineres.
5. **Estados explícitos:** controles devem comunicar default, hover, pressed, focus e disabled conforme a matriz apresentada no UI Kit.
6. **Dados com hierarquia:** números principais maiores e mais escuros; legendas, datas e metadados menores e discretos.
7. **Cor como informação:** gráficos, categorias e status usam cores distintas, mas devem manter legibilidade e não depender exclusivamente da cor.
8. **Consistência entre densidades:** controles compactos podem coexistir com cards espaçosos, desde que cada grupo mantenha alinhamento e espaçamento regulares.

## 3. Visual Identity

### Personalidade visual observada

- Leve, amigável e tecnológica.
- Predomínio de rosa claro, magenta e roxo.
- Contraste entre superfícies quase brancas e elementos de destaque saturados.
- Cantos arredondados e formas circulares em indicadores e ícones.
- Uso de gradientes em alguns cards e gráficos do dashboard.
- Aparência de painel SaaS com foco em monitoramento e gestão.

### Elementos de identidade

| Elemento | Evidência | Confiança |
|---|---|---|
| Rosa/magenta como cor de destaque | Swatch `#CC498F` no UI Kit e elementos rosa no dashboard | Alta |
| Rosa muito claro como cor de apoio | Swatch `#F4D4E6` | Alta |
| Texto quase preto | Swatch `#202020` | Alta |
| Urbanist | Nome da família aparece na prancha | Alta |
| Roxo como cor complementar | Sidebar, gráfico, card e ícones no dashboard | Média |
| Estética soft UI | Fundos claros, cartões arredondados e sombras discretas | Média |

## 4. Design Tokens

### 4.1 Colors

#### Cores explicitamente identificadas

| Token sugerido | HEX | RGB | Uso observado | Confiança |
|---|---|---|---|---|
| `color-primary` | `#CC498F` | `204, 73, 143` | Magenta primário; botões e acentos do UI Kit | Alta |
| `color-primary-soft` | `#F4D4E6` | `244, 212, 230` | Rosa claro de apoio e superfícies destacadas | Alta |
| `color-text-primary` | `#202020` | `32, 32, 32` | Texto principal | Alta |

#### Cores inferidas visualmente

Os HEX abaixo são aproximações visuais obtidas da reprodução rasterizada, não valores declarados na prancha. Ajustar por amostragem do arquivo de design original, se disponível.

| Token sugerido | HEX aproximado | Uso provável | Confiança |
|---|---|---|---|
| `color-background` | `#FFFFFF` | Fundo de áreas de conteúdo e painéis | Média |
| `color-page-tint` | `#F9EAF2` | Fundo externo rosa do dashboard | Média |
| `color-surface-subtle` | `#F7F5F8` | Blocos e painéis cinza-lilás muito claros | Média |
| `color-border-subtle` | `#E9E3E9` | Contornos discretos de campos e divisórias | Baixa |
| `color-text-secondary` | `#77717A` | Labels e metadados | Baixa |
| `color-purple` | `#7650B8` | Sidebar, gráficos e card roxo | Média |
| `color-cyan` | `#43B9D5` | Indicadores e card azul | Média |
| `color-yellow` | `#F2BE39` | Indicadores e card amarelo/laranja | Média |
| `color-orange` | `#F39A35` | Gradiente de card e destaque | Média |
| `color-success` | `#55C96B` | Status positivo na tabela/atividade | Baixa |
| `color-info` | `#42B9D5` | Indicadores informativos | Baixa |
| `color-warning` | `#F2BE39` | Destaques amarelos | Baixa |
| `color-danger` | `#D94F91` | Status rosa/vermelho; não há semântica inequívoca | Baixa |

#### Gradientes observados no dashboard

Os cards de resumo apresentam preenchimentos em gradiente, mas os pontos de cor exatos não são legíveis. Usar estas descrições em vez de assumir HEX exatos:

| Variação | Descrição | Confiança |
|---|---|---|
| Magenta | Rosa/magenta saturado com variação para rosa mais claro | Média |
| Violeta | Roxo médio com variação para violeta mais claro | Média |
| Azul | Ciano/azul com variação para azul mais claro | Média |
| Quente | Amarelo/laranja com transição para laranja | Média |

**Regra de aplicação:** usar `#CC498F` como acento primário confirmado. Não substituir automaticamente todas as cores de gráficos/status por magenta; o dashboard usa cores múltiplas para diferenciar séries e categorias.

### 4.2 Typography

| Propriedade | Valor | Status | Confiança |
|---|---|---|---|
| Família | `Urbanist` | Explicitamente identificada | Alta |
| Pesos | Regular, Medium, SemiBold | Explicitamente identificados | Alta |
| Cor principal | `#202020` | Swatch explícito | Alta |
| Estilo | Sans-serif geométrica/humanista de aparência arredondada | Leitura visual | Média |

#### Escala tipográfica sugerida

Os tamanhos exatos não aparecem na prancha. A escala abaixo é uma proposta de implementação coerente com as proporções visíveis, não uma medição oficial.

| Token | Tamanho sugerido | Peso | Line-height sugerido | Uso |
|---|---:|---|---:|---|
| `font-display` | 40–48 px | Regular | 1.1 | Amostra ampliada de tipografia; não há evidência de uso em dashboard |
| `font-h1` | 28–32 px | SemiBold | 1.2 | Título de página, se necessário |
| `font-h2` | 20–24 px | SemiBold | 1.25 | Títulos de seção |
| `font-h3` | 16–18 px | Medium/SemiBold | 1.3 | Títulos de cards |
| `font-body` | 14–16 px | Regular | 1.45 | Texto de interface |
| `font-label` | 12–13 px | Medium | 1.35 | Labels e controles |
| `font-caption` | 10–12 px | Regular | 1.35 | Metadados, legendas e timestamps |
| `font-kpi` | 24–30 px | SemiBold | 1.1 | Números de destaque |

**Letter spacing:** não identificável com segurança. Começar em `0` para texto corrente e evitar tracking excessivo.  
**Nota de implementação:** confirmar a disponibilidade dos pesos Urbanist Regular, Medium e SemiBold no projeto antes de declarar os arquivos de fonte.

### 4.3 Spacing

Não há escala numérica explícita nas imagens. O dashboard sugere uma composição baseada em múltiplos pequenos e regulares. A escala abaixo é uma normalização prática, com confiança baixa a média.

| Token | Valor sugerido | Uso |
|---|---:|---|
| `space-1` | 4 px | Distância mínima entre ícone e label |
| `space-2` | 8 px | Gaps compactos e padding interno pequeno |
| `space-3` | 12 px | Espaço entre elementos relacionados |
| `space-4` | 16 px | Padding padrão de controles/cards compactos |
| `space-5` | 20 px | Separação entre grupos |
| `space-6` | 24 px | Padding de cards e seções |
| `space-8` | 32 px | Separação entre blocos maiores |
| `space-10` | 40 px | Margens de composição |
| `space-12` | 48 px | Separação ampla entre seções |

**Padrões observados:**
- Conteúdo do dashboard é compacto, com pouca distância entre métricas relacionadas.
- Cards de KPI têm padding interno perceptível.
- A prancha do UI Kit usa margens amplas entre grupos de componentes.
- Inputs e botões têm espaçamento interno menor que os cards que os contêm.

### 4.4 Borders & Radius

| Token | Valor sugerido | Aplicação | Confiança |
|---|---:|---|---|
| `radius-sm` | 6–8 px | Inputs, pequenos controles e badges | Média |
| `radius-md` | 10–14 px | Botões e cards compactos | Média |
| `radius-lg` | 16–20 px | Cards e painéis | Média |
| `radius-pill` | 999 px | Botões em formato cápsula e controles circulares | Alta |
| `border-width` | 1 px | Contornos finos | Média |
| `border-color` | `#E9E3E9` aproximado | Bordas discretas | Baixa |

A prancha apresenta contornos finos e tracejados em caixas de demonstração; eles parecem delimitar áreas do próprio UI Kit, não necessariamente um estilo de borda de produto. Não reutilizar a borda tracejada como padrão de cards sem confirmação.

### 4.5 Shadows & Effects

| Efeito | Descrição | Confiança |
|---|---|---|
| Sombra de painel | Sombra externa muito suave no dashboard, separando o painel do fundo rosa | Média |
| Superfícies elevadas | Cards brancos sobre fundo claro, com separação principalmente por superfície e sombra discreta | Média |
| Gradientes | Presentes em cards de métricas e em áreas de gráfico | Alta |
| Transparência | Preenchimentos suaves em áreas de gráfico; opacidade exata não identificável | Média |
| Blur | Não há evidência suficiente de blur de interface; o desfoque da imagem decorativa é parte da fotografia/arte | Baixa |

Evitar sombras escuras ou muito profundas. O relevo é sutil e deve preservar a sensação leve da interface.

### 4.6 Layout & Grid

#### Dashboard

- Aplicação desktop em um painel branco centralizado sobre fundo rosa-claro.
- Sidebar fixa à esquerda, estreita em relação à largura total.
- Header horizontal no topo da área principal.
- Conteúdo organizado em blocos: resumo/linha de gráfico e donut, cards de KPI, atividade recente e tabela.
- Colunas internas com proporções assimétricas; a tabela ocupa uma área ampla na parte inferior direita.
- Alinhamento predominante à esquerda dentro dos cards.
- Separação entre áreas feita por margens, superfícies e divisórias discretas.

#### UI Kit

- Prancha em grade modular de cartões de demonstração.
- Blocos com largura e altura variáveis, mas alinhados a uma malha comum.
- Seções identificadas por títulos curtos.
- Controles apresentados lado a lado para comparar estados.
- A imagem decorativa ocupa um bloco grande no quadrante inferior direito.

#### Tela de Login

- Composição desktop dividida em duas colunas assimétricas sobre fundo rosa-claro com formas orgânicas suaves e atmosfera fotográfica desfocada.
- **Coluna esquerda (~42%):** card branco elevado (`max-width: ~430 px`, cantos bem arredondados) centralizando marca, boas-vindas, formulário de autenticação, botões sociais e rodapé de cadastro.
- **Coluna direita (~58%):** bloco editorial com título de destaque (palavra-chave em `#CC498F`), subtítulo curto, traço divisor magenta, três pilares com ícones em cartões quadrados translúcidos e um mini preview inclinado do dashboard abaixo.

#### Medidas

Não é possível deduzir dimensões reais de container, colunas ou gutters sem conhecer o tamanho original do frame. Como ponto de partida para reprodução desktop, usar container fluido com largura máxima adequada ao produto e grid de 12 colunas; isso é uma recomendação de implementação, não uma característica comprovada da referência.

### 4.7 Breakpoints

As imagens mostram composições desktop e uma prancha de componentes, mas não fornecem uma sequência responsiva comparável. Breakpoints não podem ser extraídos com confiabilidade.

Sugestão técnica inicial, a validar:
- Mobile: `< 640 px`
- Tablet: `640–1023 px`
- Desktop: `≥ 1024 px`

Esses valores são convenções de implementação e **não** tokens observados. Em telas estreitas, priorizar reflow de cards, tabela com scroll horizontal ou apresentação alternativa e sidebar recolhida.

## 5. Components

### 5.1 Buttons

**Evidência:** a prancha mostra botões em formato cápsula e diferentes tamanhos/formatos, com linhas identificadas como Default, Hover, Pressed, Focus e Disabled.

| Propriedade | Característica |
|---|---|
| Forma | Pill/cápsula, com extremidades totalmente arredondadas |
| Primário | Preenchimento magenta `#CC498F` |
| Texto | Branco sobre botão primário; texto escuro/cinza em estados neutros |
| Ícones | Alguns botões incluem ícone circular/ação à direita |
| Altura | Aproximadamente 30–40 px na prancha; estimativa |
| Padding | Horizontal compacto a médio; estimativa de 12–18 px |
| Raio | `999 px` |
| Tipografia | Urbanist, provável Medium |
| Confiança | Alta para forma e estados; média para dimensões |

#### Estados identificados

| Estado | Aparência observada |
|---|---|
| Default | Fundo magenta e texto claro no botão primário |
| Hover | Variação visual do preenchimento; parece mais claro ou alterado |
| Pressed | Variação de tom/contraste |
| Focus | Contorno/realce adicional em torno do controle |
| Disabled | Aparência esmaecida, baixo contraste e fundo claro/cinza |

Os estados são nomeados explicitamente, mas os valores cromáticos de cada estado não são legíveis. Não atribuir HEX específico a hover/pressed/focus sem fonte original.

#### Variações

- Botão textual com ícone/indicador à direita.
- Botão compacto circular com ícone.
- Botão neutro/secondary.
- Botão primário preenchido.

### 5.2 Inputs

**Evidência:** a prancha mostra campos com os rótulos Default, Hover, Focused, Filled, Disabled e Error.

| Propriedade | Característica |
|---|---|
| Forma | Retangular com cantos arredondados |
| Fundo | Branco ou rosa muito claro em foco |
| Borda | Fina, cinza/rosa suave |
| Texto | `#202020` para conteúdo; placeholder cinza |
| Altura | Cerca de 30–36 px na prancha; estimativa |
| Raio | Aproximadamente 8–12 px; estimativa |
| Padding | Horizontal compacto; estimativa |
| Tipografia | Urbanist Regular/Medium |
| Confiança | Alta para estados; média para aparência/dimensões |

#### Estados identificados

- **Default:** campo claro, placeholder discreto.
- **Hover:** alteração sutil do contorno.
- **Focused:** fundo rosa claro e/ou borda magenta.
- **Filled:** texto preenchido em cor escura.
- **Disabled:** superfície cinza clara e texto esmaecido.
- **Error:** fundo rosa muito claro e mensagem/contorno em tom rosado.

A imagem não mostra claramente mensagens de erro longas, ícones de validação ou regras de acessibilidade.

### 5.3 Cards

#### Cards de KPI do dashboard

| Propriedade | Característica |
|---|---|
| Forma | Retangular horizontal, cantos arredondados |
| Cores | Quatro variações visíveis: magenta, roxo, azul/ciano e amarelo/laranja |
| Fundo | Gradientes saturados |
| Conteúdo | Rótulo pequeno, valor numérico destacado e micrográfico/ícone |
| Texto | Branco ou muito claro |
| Padding | Médio; estimado em 16–20 px |
| Raio | Aproximadamente 12–16 px |
| Confiança | Alta para estrutura e cores gerais; média para dimensões |

#### Cards de conteúdo

- Superfície branca ou quase branca.
- Agrupam gráficos, atividade e tabela.
- Títulos pequenos no topo.
- Divisões internas discretas.
- Sombra leve ou contraste de superfície.

Não há evidência de cards com bordas grossas. Priorizar superfície e espaçamento.

### 5.4 Navigation

#### Sidebar

- Navegação vertical à esquerda do dashboard.
- Marca/área de identidade no topo, com fundo em gradiente magenta-roxo.
- Lista de destinos com ícones pequenos e labels.
- Item atual parece indicado por acento vertical magenta na margem esquerda e/ou destaque no item.
- Fundo branco ou quase branco.
- Densidade compacta, com distância vertical regular.

#### Header / Top bar

- Barra horizontal no topo da área de conteúdo.
- Ícone de menu ou controle de recolhimento próximo ao início.
- Ícones utilitários e avatar no canto direito.
- Fundo claro, sem separação pesada.

#### Tabs

O gráfico superior apresenta opções temporais (por exemplo, day/week/month/year); uma opção aparece sublinhada/realçada em magenta. Tratar como tabs/segmentos de filtro, mas o comportamento exato não é verificável.

### 5.5 Feedback

#### Badges e status

A tabela do dashboard mostra pequenos rótulos coloridos em formato arredondado para status. As cores variam (rosa, roxo, azul/ciano, amarelo e verde). Os nomes/semântica de todos os estados não são suficientemente legíveis.

- Usar badges compactos, com texto curto.
- Manter contraste entre texto e fundo.
- Não inferir que uma cor específica representa sucesso/erro sem confirmar a legenda do produto.

#### Focus e Error

O UI Kit explicita estados de foco e erro nos campos e foco nos botões. O foco deve ser visível, não apenas uma mudança de cor quase imperceptível.

### 5.6 Data Display

#### Gráficos

- **Gráfico de linhas/área:** múltiplas séries com curvas suaves; rosa e roxo; preenchimentos translúcidos abaixo das linhas.
- **Gráfico donut:** anel segmentado com rosa, roxo e amarelo; percentuais apresentados abaixo.
- **Micrográficos:** linhas e pequenas barras dentro dos cards de KPI.
- **Indicadores numéricos:** valor grande com legenda pequena.

A imagem não permite extrair escalas, espessuras exatas, tooltips, interações ou biblioteca de gráficos.

#### Tabela

- Cabeçalho escuro (grafite/azul muito escuro) com texto claro.
- Linhas compactas sobre fundo claro.
- Colunas alinhadas e separação visual discreta.
- Status em badges coloridos na última coluna.
- Paginação no rodapé, com página ativa destacada em magenta.

#### Atividade recente

- Lista vertical de eventos.
- Cada linha inclui marcador circular colorido, título, texto auxiliar e referência temporal.
- Ícones/marcadores codificados por cor.
- Hierarquia: título mais forte; descrição e horário menores.

### 5.7 Outros componentes identificados

#### Search

- Campo de busca compacto com ícone de lupa.
- Exemplo de estado vazio/placeholder e lista de sugestões/resultados abaixo.
- Resultados aparecem como linhas textuais simples.
- Contorno fino e cantos arredondados.
- Não há evidência suficiente para documentar comportamento de autocomplete, teclado ou seleção.

#### Select / Sorting

- A prancha mostra um controle de seleção com aparência pill.
- Há uma lista aberta com opções empilhadas em um painel retangular arredondado.
- O rótulo “Sorting” indica uso para ordenação.
- Estados Default, Hover, Pressed, Focus e Disabled aparecem como exemplos.
- Não é possível inferir animação, posicionamento adaptativo ou comportamento de teclado.

#### Sliders

- A prancha mostra controles de navegação/seleção com setas circulares magenta ou cinza.
- Exibe contador semelhante a `1/10`.
- Há exemplos de alinhamento à direita, à direita e esquerda e à esquerda.
- Também são mostrados exemplos de checkbox marcado, desmarcado e desabilitado.
- Não há trilho contínuo de slider claramente identificável; não assumir um slider de faixa numérica convencional.

#### Checkboxes

- Quadrados pequenos com borda cinza.
- Estado selecionado com preenchimento magenta e marca clara.
- Estado desabilitado com baixo contraste.
- Rótulos curtos ao lado.

#### Ícones utilitários

A prancha contém exemplos de ícones de busca, calendário, coração, pasta, edição e outros símbolos. Não há identificação de biblioteca.

#### Avatares e indicadores circulares

O dashboard mostra pequenos avatares/ícones circulares e indicadores coloridos junto a atividades e métricas. O estilo de avatar não é detalhado o suficiente para definir regras de fotografia ou ilustração.

### 5.8 Tela de Login (Autenticação)

A referência da tela de entrada (**Bistrô NeoGourmet**) define um conjunto específico de padrões compostos sobre os tokens de cor e tipografia do sistema:

#### Card de Autenticação

| Propriedade | Valor / Padrão observado |
|---|---|
| Superfície | `#FFFFFF` com borda sutil clara |
| Raio de borda | Extra arredondado (`24–28 px`) |
| Sombra | Suave com leve matiz rosado (`0 24px 64px rgba(204, 73, 143, 0.14)`) |
| Padding interno | Generoso (`28–36 px`) |

#### Cabeçalho e Marca

- Ícone de chapéu de chef em contorno `#CC498F` dentro de base suave `#F4D4E6` (ou alinhado à esquerda do texto).
- Tipografia em dois níveis: rótulo superior discreto (`Bistrô`) e nome principal (`Neo` em `#202020` + `Gourmet` em `#CC498F`).
- Título de boas-vindas (`Bem-vindo de volta!`) em peso Bold/SemiBold (`24–28 px`), seguido de subtítulo em `#77717A` (`12–13 px`).

#### Campos de Login em Cápsula

- Diferente dos inputs de formulário interno (`radius-sm`/`radius-md`), os campos da tela de login usam formato **pill** (`999 px`) e altura confortável (`~44 px`).
- Ícone linear à esquerda em `#77717A` (`envelope` para E-mail, `cadeado` para Senha).
- Campo de senha com botão de alternância de visibilidade (ícone de olho) à direita.
- Estados seguem a matriz da seção 5.2 (Default, Hover, Focus em `#CC498F`/`#F4D4E6` e Error em `#D94F91` sobre fundo rosado claro).

#### Opções, CTA Principal e Login Social

- **Linha auxiliar:** checkbox quadrado arredondado em `#CC498F` (`Lembrar de mim`) à esquerda e link textual em `#CC498F` (`Esqueceu sua senha?`) à direita.
- **CTA primário (`Entrar →`):** botão pill em largura total, altura `~44 px`, texto branco e gradiente magenta horizontal (`#B9327A` → `#DA4D96`) com sombra rosada suave.
- **Divisor e provedores:** linha horizontal sutil (`#E9E3E9`) com rótulo central `Ou continue com`, seguida de dois botões pill secundários lado a lado (`Continuar com Google` e `Continuar com Apple`) com fundo branco, borda `#E9E3E9` e ícone da marca à esquerda.
- **Rodapé:** texto discreto em `#77717A` com link de ação em `#CC498F` (`Ainda não tem uma conta? Criar conta`), podendo alternar o próprio card para o modo de cadastro.

#### Coluna de Destaque & Preview

- **Fundo ambiental:** gradiente rosa muito claro com formas orgânicas/bokeh translúcidas.
- **Headline:** título grande com destaque cromático na palavra principal (`Clientes` em `#CC498F`), subtítulo curto e barra horizontal magenta (`40 px × 4 px`, pill).
- **Três pilares:** grade de 3 colunas com ícones magenta em blocos quadrados claros (`border-radius: 12 px`) e legenda curta abaixo de cada ícone.
- **Preview do painel:** miniatura inclinada (`rotate(-2deg)`) do dashboard branco com sidebar compacta, 3 mini cards de KPI, gráfico de área rosa e gráfico donut, reforçando a estética do produto antes mesmo do acesso.

## 6. Iconography

- Estilo visual predominantemente simples, linear ou preenchido de forma minimalista.
- Ícones pequenos, adequados a navegação e controles compactos.
- Alguns ícones aparecem dentro de círculos coloridos.
- A prancha mistura exemplos de ícones lineares e preenchidos; pode haver mais de um conjunto ou variação de peso.
- Não há evidência suficiente para afirmar uso de Font Awesome, Material Icons, Lucide ou outra biblioteca.

**Recomendação de consistência:** escolher uma única família de ícones compatível com os exemplos e manter tamanho, espessura de traço e alinhamento consistentes. Essa escolha é uma decisão de implementação, não uma extração da imagem.

## 7. Imagery & Graphics

- A segunda referência inclui uma imagem macro/abstrata em tons de rosa, com aparência de estruturas moleculares ou microscópicas.
- A imagem funciona como elemento visual editorial/decorativo, não como componente de interface.
- O dashboard não apresenta fotografia de conteúdo; a linguagem gráfica é dominada por gráficos, ícones e dados.
- Os gráficos usam curvas suaves, preenchimentos translúcidos e cores saturadas.
- Os cards coloridos usam gradientes e microvisualizações.

Não é possível identificar origem, técnica de produção ou banco de imagens da arte decorativa.

## 8. Interaction Patterns

| Padrão | Evidência | Observação |
|---|---|---|
| Estados de botão | Default, Hover, Pressed, Focus, Disabled | Nomeados na prancha |
| Estados de input | Default, Hover, Focused, Filled, Disabled, Error | Nomeados na prancha |
| Seleção de período | Opções temporais acima do gráfico | Um item parece ativo |
| Ordenação | Select/dropdown na área Sorting | Lista aberta demonstrada |
| Busca | Campo e lista de resultados/sugestões | Comportamento detalhado não visível |
| Paginação | Controles no rodapé da tabela | Página atual destacada |
| Navegação lateral | Menu com item ativo | Sidebar do dashboard |
| Filtros/indicadores | Cards e métricas resumidas | Interação não confirmada |
| Autenticação (Login) | Visibilidade de senha, lembrar sessão e alternância Entrar / Criar conta | Validação inline com estado Error e acesso rápido por provedores sociais |

Não há evidência suficiente para documentar transições, duração de animações, gestos, atalhos de teclado ou regras de validação.

## 9. Responsive Guidelines

Não há screenshots mobile suficientes para inferir comportamento responsivo real. As recomendações abaixo são hipóteses de implementação para preservar a linguagem visual:

- **Sidebar:** recolher para navegação compacta ou drawer em telas estreitas.
- **Cards KPI:** reduzir de quatro colunas para duas e depois uma, sem comprimir o conteúdo interno.
- **Gráficos:** manter largura fluida; simplificar legendas e evitar rótulos sobrepostos.
- **Tabela:** permitir scroll horizontal ou converter linhas em cartões quando necessário.
- **Atividade:** manter ordem vertical e reduzir metadados secundários.
- **UI Kit:** reorganizar os blocos em uma única coluna em viewport mobile.
- **Tela de Login:** em viewports `< 1024 px`, empilhar o card de login no topo com largura total (`max-width: 430 px` centralizado) e simplificar ou ocultar o preview inclinado do dashboard em telas `< 640 px` para manter o formulário imediatamente visível acima da dobra.
- **Inputs e botões:** preservar áreas de toque confortáveis, sem alterar o raio pill característico.

Essas diretrizes são propostas e devem ser validadas com testes em dispositivos reais.

## 10. Design Guidelines

### Do

- Usar Urbanist quando a família estiver disponível.
- Aplicar `#CC498F` como acento principal confirmado.
- Usar `#F4D4E6` como apoio suave, sem aplicá-lo indiscriminadamente em grandes áreas.
- Usar `#202020` para texto principal.
- Construir cards com superfícies claras, raios arredondados e sombras sutis.
- Manter números e métricas com hierarquia clara.
- Reservar cores múltiplas para séries, categorias e estados que precisem ser diferenciados.
- Exibir estados de foco, erro e desabilitado de forma perceptível.
- Usar gradientes com moderação, especialmente nos cards de KPI.

### Don't

- Não inventar tokens exatos para cores que só aparecem em raster.
- Não aplicar gradiente em todos os componentes.
- Não usar magenta para todo texto ou toda superfície.
- Não misturar raios muito quadrados com botões pill sem uma justificativa de hierarquia.
- Não usar sombras fortes que alterem a estética leve.
- Não assumir uma biblioteca de ícones ou de gráficos sem evidência.
- Não interpretar as bordas tracejadas da prancha como padrão global de contêineres.
- Não atribuir semântica de sucesso/erro às cores do dashboard sem conhecer os rótulos correspondentes.

### Regras de hierarquia

1. Título da página ou seção.
2. Métrica/valor ou ação principal.
3. Rótulo explicativo.
4. Metadados, timestamps e texto auxiliar.

### Regras de composição do dashboard

- Preservar a sidebar como eixo persistente de navegação em desktop.
- Alinhar cards e painéis a uma malha comum.
- Agrupar visualizações relacionadas em um mesmo painel.
- Evitar excesso de divisórias: preferir espaço e contraste de superfície.
- Manter tabela e feed de atividades visualmente distintos, mas com o mesmo sistema de tipografia e espaçamento.

## 11. Inconsistencies & Observations

1. **Relação entre as referências não confirmada:** o dashboard e o UI Kit podem representar o mesmo ecossistema visual, mas as imagens não provam isso.
2. **Tipografia:** Urbanist está explicitamente identificada na prancha; não é possível confirmar que o dashboard usa a mesma família.
3. **Paleta:** apenas três cores têm HEX explicitamente legíveis. As demais foram descritas visualmente ou estimadas.
4. **Dashboard:** a interface usa roxo, ciano, amarelo e laranja de forma proeminente, enquanto a prancha enfatiza magenta e rosa. Isso pode ser uma paleta estendida ou uma diferença entre projetos.
5. **Estados:** os nomes dos estados são legíveis, mas os valores exatos de cor e as mudanças entre estados não são recuperáveis.
6. **Dimensões:** não há escala, grade ou medidas de exportação originais. Tamanhos e espaçamentos propostos são aproximações.
7. **Responsividade:** não há evidência suficiente de breakpoints ou rearranjo mobile.
8. **Acessibilidade:** contraste, foco por teclado e dimensões mínimas de toque não podem ser validados apenas pelas imagens.
9. **Gráficos:** não é possível identificar a biblioteca, dados reais, escalas ou interações.
10. **Ícones:** não há metadados que permitam identificar a família usada.

## 12. Confidence & Assumptions

### Escala de confiança

- **Alta:** informação explicitamente escrita/identificável na imagem.
- **Média:** padrão visual consistente e claramente observável, mas sem valor técnico exato.
- **Baixa:** estimativa, convenção sugerida ou interpretação que depende de contexto ausente.

### Matriz de confiança

| Item | Nível | Motivo |
|---|---|---|
| Cor `#CC498F` | Alto | HEX legível na prancha |
| Cor `#F4D4E6` | Alto | HEX legível na prancha |
| Cor `#202020` | Alto | HEX legível na prancha |
| Família Urbanist | Alto | Nome legível na prancha |
| Pesos Regular, Medium, SemiBold | Alto | Nomes legíveis na prancha |
| Estados de botões | Alto | Estados nomeados na prancha |
| Estados de inputs | Alto | Estados nomeados na prancha |
| Cards KPI com gradientes | Alto | Visíveis no dashboard |
| Sidebar e estrutura do dashboard | Alto | Claramente visíveis |
| Roxo/ciano/amarelo como cores de apoio | Médio | Observação visual, sem HEX explícito |
| Raios em pixels | Médio/Baixo | Estimativa a partir de raster |
| Escala de espaçamento | Baixo | Normalização proposta, não medida |
| Escala de fonte em pixels | Baixo | Proposta proporcional, não medida |
| Sombras e opacidades | Baixo/Médio | Efeito visual sutil sem dados técnicos |
| Breakpoints | Baixo | Não há exemplos responsivos suficientes |
| Biblioteca de ícones/gráficos | Baixo | Não identificável |
| Mesmo sistema para as duas imagens | Baixo/Médio | Compatibilidade visual parcial, sem confirmação |

### Premissas de implementação

- Os três HEX declarados devem ser tratados como tokens confirmados.
- Todos os demais valores numéricos sugeridos são provisórios.
- A família Urbanist deve ser usada como referência tipográfica principal apenas se o projeto confirmar que a prancha pertence ao mesmo produto.
- A paleta adicional do dashboard deve ser reconstruída por amostragem dos arquivos originais ou validada com o designer.
- Os estados de interação devem ser reproduzidos visualmente, mas seus valores exatos precisam de confirmação.
- Este documento descreve o que é visível nas duas imagens; não representa um inventário completo de componentes, regras de negócio ou especificações de acessibilidade.

---

## Appendix A — Suggested CSS custom properties

> Os três primeiros valores são extraídos diretamente da prancha. Os demais são sugestões provisórias e estão comentados para não serem confundidos com tokens confirmados.

```css
:root {
  /* Confirmed from the UI Kit reference */
  --color-primary: #CC498F;
  --color-primary-soft: #F4D4E6;
  --color-text-primary: #202020;

  /* Visual estimates — validate against source design files */
  --color-background: #FFFFFF;
  --color-page-tint: #F9EAF2;
  --color-surface-subtle: #F7F5F8;
  --color-border-subtle: #E9E3E9;
  --color-text-secondary: #77717A;
  --color-purple: #7650B8;
  --color-cyan: #43B9D5;
  --color-yellow: #F2BE39;
  --color-orange: #F39A35;
  --color-success: #55C96B;

  --font-family-primary: "Urbanist", sans-serif;

  /* Provisional spacing scale */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;

  /* Provisional radii */
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 18px;
  --radius-pill: 999px;
}
```

## Appendix B — Implementation checklist

- [ ] Confirmar se o dashboard e o UI Kit pertencem ao mesmo produto.
- [ ] Obter arquivos originais ou amostras em resolução maior para validar cores e dimensões.
- [ ] Confirmar os arquivos/pesos da fonte Urbanist.
- [ ] Validar contraste de texto, badges e estados.
- [ ] Definir tokens definitivos de espaçamento, radius e sombra.
- [ ] Documentar breakpoints a partir de layouts responsivos reais.
- [ ] Confirmar biblioteca e tamanho padrão dos ícones.
- [ ] Especificar estados de interação e comportamento de teclado.
