from flask import Flask, render_template_string, abort, url_for

app = Flask(__name__)

STAGES = [{'id': 'definicao_categoria', 'ordem': '01', 'titulo': 'Definição da Categoria', 'subtitulo': 'Determinar o agrupamento de produtos que será gerenciado', 'icone': '🧩', 'cor': '#f97316', 'resumo': 'É a etapa em que a empresa define quais produtos pertencem à categoria, quais necessidades do consumidor ela atende e quais limites serão usados para análise, compra, exposição e gestão.', 'conceito': 'A definição da categoria é o ponto de partida da gestão por categorias. Nessa fase, a empresa deixa de olhar os produtos apenas como SKUs isolados e passa a agrupá-los conforme a lógica de compra do consumidor. No varejo alimentar, uma categoria pode ser ampla, como Bebidas, ou mais específica, como Refrigerantes, Cervejas, Cafés, Limpeza de Roupas, Higiene Infantil ou FLV.', 'atividades': ['Definir quais produtos entram e quais ficam fora da categoria.', 'Organizar subcategorias, segmentos, famílias, marcas e SKUs.', 'Entender a missão de compra do consumidor.', 'Separar produtos substitutos, complementares e geradores de tráfego.', 'Padronizar nomenclaturas para facilitar análise de vendas e margem.', 'Validar se a estrutura faz sentido para loja, compras, fornecedor e cliente.'], 'indicadores': ['Número de SKUs por categoria', 'Venda por subcategoria', 'Participação por segmento', 'Margem por família', 'Ruptura por SKU', 'Giro por item', 'Dispersão de sortimento'], 'ferramentas': ['Árvore de decisão do consumidor', 'Hierarquia mercadológica', 'Curva ABC', 'Análise de cesta', 'Cadastro padronizado de produtos', 'Mapa de segmentos'], 'exemplo': 'Em vez de analisar todos os produtos de limpeza juntos, o varejista separa Limpeza de Roupas em sabão em pó, sabão líquido, amaciante, tira-manchas e alvejantes. Isso permite avaliar melhor preço, margem, exposição e ruptura de cada grupo.', 'riscos': ['Criar categorias baseadas apenas na visão interna da empresa.', 'Misturar produtos com missões de compra diferentes.', 'Ter cadastro desorganizado e difícil de analisar.', 'Gerenciar SKUs sem entender o papel deles na categoria.'], 'proxima': 'papel_categoria'}, {'id': 'papel_categoria', 'ordem': '02', 'titulo': 'Papel da Categoria', 'subtitulo': 'Definir a função estratégica da categoria dentro da loja', 'icone': '🎯', 'cor': '#0ea5e9', 'resumo': 'É a etapa em que a empresa decide qual papel cada categoria terá na estratégia do negócio: gerar tráfego, margem, conveniência, imagem de preço, diferenciação ou rotina de compra.', 'conceito': 'Nem toda categoria tem a mesma função dentro do varejo. Algumas atraem clientes para a loja, outras geram margem, outras constroem imagem de preço, enquanto algumas existem para completar a cesta e dar conveniência ao consumidor. Definir o papel da categoria evita decisões equivocadas.', 'atividades': ['Classificar a categoria conforme sua importância para o cliente e para o negócio.', 'Definir se a categoria será destino, rotina, conveniência, sazonal ou ocasional.', 'Avaliar contribuição da categoria em venda, margem, tráfego e fidelização.', 'Comparar o desempenho da categoria com concorrentes e mercado.', 'Definir expectativa estratégica: crescer venda, margem, frequência ou percepção de preço.', 'Alinhar o papel da categoria com o posicionamento da bandeira.'], 'indicadores': ['Participação na venda total', 'Participação na margem', 'Frequência de compra', 'Penetração nos cupons', 'Ticket médio com a categoria', 'Elasticidade de preço', 'Importância na imagem de preço'], 'ferramentas': ['Matriz de papel da categoria', 'Análise de cesta', 'Benchmark de mercado', 'Pesquisa de shopper', 'Painel de vendas por categoria', 'Análise de margem e tráfego'], 'exemplo': 'Arroz, feijão, leite e café podem ser categorias de rotina ou destino em muitos supermercados, pois influenciam percepção de preço e frequência de visita. Já itens gourmet podem ter papel de diferenciação e margem.', 'riscos': ['Tratar todas as categorias com a mesma estratégia.', 'Buscar alta margem em categoria que define imagem de preço.', 'Investir muito espaço em categoria pouco relevante para o cliente.', 'Não diferenciar categorias de tráfego, margem e conveniência.'], 'proxima': 'diagnostico'}, {'id': 'diagnostico', 'ordem': '03', 'titulo': 'Diagnóstico da Categoria', 'subtitulo': 'Analisar desempenho, consumidor, concorrência e oportunidades', 'icone': '🔎', 'cor': '#8b5cf6', 'resumo': 'É a etapa analítica da gestão de categorias. Aqui são avaliados dados de venda, margem, ruptura, estoque, giro, concorrência, comportamento do cliente e oportunidades de melhoria.', 'conceito': 'O diagnóstico revela onde a categoria está forte, onde está fraca e quais problemas precisam ser atacados. Ele combina dados internos da empresa com informações externas de mercado e concorrência. No varejo alimentar, identifica SKUs de baixa venda, produtos com alta ruptura, itens com excesso de estoque e distorções de preço.', 'atividades': ['Analisar venda, margem, ruptura, estoque e giro por SKU.', 'Comparar desempenho entre lojas, regiões, canais e períodos.', 'Avaliar curva ABC e contribuição de cada item.', 'Identificar excesso de sortimento, lacunas e itens redundantes.', 'Comparar preços e sortimento com concorrentes.', 'Analisar comportamento do consumidor, cesta e frequência de compra.'], 'indicadores': ['Venda líquida', 'Margem bruta', 'Ruptura', 'Giro de estoque', 'Cobertura', 'Sell-out', 'Participação por SKU', 'Venda perdida estimada'], 'ferramentas': ['Dashboard de categoria', 'Curva ABC/XYZ', 'Análise SWOT da categoria', 'Benchmark concorrencial', 'Pesquisa de preço', 'Análise de cesta de compra'], 'exemplo': 'Na categoria Café, o diagnóstico mostra que 20% dos SKUs representam 80% da venda, alguns itens premium têm boa margem, mas baixa exposição, e há ruptura recorrente nas marcas líderes durante promoções.', 'riscos': ['Tomar decisão sem dados confiáveis.', 'Analisar apenas venda e ignorar margem e estoque.', 'Não diferenciar problema de preço, sortimento, abastecimento ou exposição.', 'Usar médias gerais sem olhar loja, canal e perfil de cliente.'], 'proxima': 'estrategia'}, {'id': 'estrategia', 'ordem': '04', 'titulo': 'Estratégia da Categoria', 'subtitulo': 'Definir objetivos, posicionamento e prioridades de crescimento', 'icone': '🧭', 'cor': '#22c55e', 'resumo': 'É a etapa em que os dados do diagnóstico são transformados em direção estratégica: crescer venda, melhorar margem, reduzir ruptura, ampliar penetração, aumentar ticket ou defender imagem de preço.', 'conceito': 'A estratégia da categoria define para onde a empresa quer levar aquela categoria. Ela deve respeitar o papel definido anteriormente e considerar o posicionamento da loja, perfil do cliente, concorrência e rentabilidade.', 'atividades': ['Definir metas de venda, margem, ruptura e participação.', 'Escolher prioridades: preço, sortimento, exposição, promoção ou abastecimento.', 'Definir posicionamento frente à concorrência.', 'Decidir quais segmentos serão ampliados, reduzidos ou reposicionados.', 'Alinhar estratégia com compras, operação, marketing e abastecimento.', 'Criar plano de ação por categoria, loja ou cluster.'], 'indicadores': ['Crescimento de venda', 'Margem bruta', 'Market share estimado', 'Penetração nos cupons', 'Ruptura alvo', 'Participação de marca própria', 'Rentabilidade por metro linear'], 'ferramentas': ['Matriz de estratégia por categoria', 'OKRs ou metas por categoria', 'Plano tático comercial', 'Clusterização de lojas', 'Análise de posicionamento', 'Mapa de oportunidades'], 'exemplo': 'Após diagnóstico, a rede decide que Café será uma categoria de margem e diferenciação. A estratégia passa a incluir cafés especiais, melhor exposição, marca própria e promoções menos agressivas nas linhas premium.', 'riscos': ['Criar estratégia genérica sem foco.', 'Desalinhar papel da categoria e metas comerciais.', 'Prometer crescimento sem ajustar sortimento e abastecimento.', 'Não traduzir estratégia em ações operacionais.'], 'proxima': 'sortimento'}, {'id': 'sortimento', 'ordem': '05', 'titulo': 'Sortimento', 'subtitulo': 'Definir quais produtos, marcas e tamanhos estarão disponíveis', 'icone': '🛍️', 'cor': '#ef4444', 'resumo': 'É a etapa em que o varejista decide o conjunto ideal de produtos da categoria, equilibrando variedade, profundidade, espaço físico, perfil do cliente, margem, giro e disponibilidade.', 'conceito': 'Sortimento é uma das decisões mais críticas da gestão de categorias. Sortimento amplo demais aumenta complexidade, estoque parado e ruptura operacional. Sortimento enxuto demais pode reduzir escolha, venda e competitividade.', 'atividades': ['Definir SKUs obrigatórios, opcionais e sazonais.', 'Racionalizar itens de baixa venda ou baixa margem.', 'Incluir produtos que atendam lacunas de consumo.', 'Ajustar sortimento por cluster de loja.', 'Avaliar marcas líderes, regionais, econômicas, premium e marca própria.', 'Definir profundidade por segmento, tamanho e faixa de preço.'], 'indicadores': ['Venda por SKU', 'Margem por SKU', 'Giro por item', 'Ruptura por SKU', 'Cobertura de estoque', 'Itens sem venda', 'Participação de novos produtos'], 'ferramentas': ['Curva ABC', 'Matriz de sortimento', 'Cluster de lojas', 'Análise de substituição', 'Racionalização de SKUs', 'Árvore de decisão do shopper'], 'exemplo': 'Uma loja de bairro com espaço limitado reduz SKUs duplicados de amaciante, mantém marcas líderes e econômicas, inclui embalagens menores de maior giro e retira itens premium sem aderência ao público local.', 'riscos': ['Ter muitos SKUs semelhantes competindo entre si.', 'Retirar item de baixa venda que é importante para completar cesta.', 'Definir o mesmo sortimento para lojas com públicos diferentes.', 'Cadastrar produtos sem plano de abastecimento e exposição.'], 'proxima': 'precificacao'}, {'id': 'precificacao', 'ordem': '06', 'titulo': 'Precificação', 'subtitulo': 'Definir preços, margens e imagem de competitividade', 'icone': '🏷️', 'cor': '#14b8a6', 'resumo': 'É a etapa em que a empresa define a política de preços da categoria, equilibrando margem, competitividade, elasticidade, percepção de valor, concorrência e estratégia comercial.', 'conceito': 'Precificação não é apenas aplicar margem sobre custo. Uma boa política de preço considera papel da categoria, sensibilidade do cliente, preços dos concorrentes, elasticidade, margem desejada, verbas comerciais e posicionamento da bandeira.', 'atividades': ['Definir preço regular, promocional e preço de entrada.', 'Analisar margem, custo, imposto, verba e competitividade.', 'Mapear itens sensíveis a preço.', 'Comparar preços com concorrentes relevantes.', 'Definir arquitetura de preço entre marcas, tamanhos e segmentos.', 'Monitorar impacto do preço em venda, margem e volume.'], 'indicadores': ['Margem bruta', 'Preço médio', 'Elasticidade de preço', 'Índice de competitividade', 'Volume vendido', 'Markup', 'Percepção de preço'], 'ferramentas': ['Pesquisa de preço', 'Arquitetura de preço', 'Elasticidade', 'Simulador de margem', 'Preço psicológico', 'Análise de concorrência'], 'exemplo': 'Na categoria Leite UHT, a rede acompanha diariamente os preços dos concorrentes e trabalha margem mais controlada nos itens líderes, compensando rentabilidade em produtos complementares ou versões premium.', 'riscos': ['Aumentar preço sem entender elasticidade.', 'Reduzir preço sem calcular impacto na margem.', 'Ignorar itens de imagem de preço.', 'Criar diferença incoerente entre embalagens e marcas.'], 'proxima': 'promocao'}, {'id': 'promocao', 'ordem': '07', 'titulo': 'Promoção e Calendário Comercial', 'subtitulo': 'Planejar ações para gerar tráfego, volume, margem e giro', 'icone': '📣', 'cor': '#eab308', 'resumo': 'É a etapa que organiza campanhas, ofertas, tabloides, ações sazonais, combos e ativações comerciais com objetivos claros de venda, margem, giro, tráfego ou fidelização.', 'conceito': 'Promoção deve ser planejada, não improvisada. Ela precisa estar conectada à estratégia da categoria, ao calendário sazonal, ao estoque disponível, à verba dos fornecedores e à capacidade operacional da loja.', 'atividades': ['Definir calendário promocional por categoria e período.', 'Selecionar produtos com potencial de tráfego, margem ou giro.', 'Negociar verbas, descontos e volumes com fornecedores.', 'Planejar estoque necessário para suportar a campanha.', 'Executar comunicação em loja, tabloide, aplicativo e canais digitais.', 'Medir resultado pós-promoção.'], 'indicadores': ['Incremento de venda', 'Margem promocional', 'Ruptura durante campanha', 'ROI promocional', 'Volume vendido', 'Estoque pós-promoção', 'Participação da promoção na venda'], 'ferramentas': ['Calendário promocional', 'Análise pós-promoção', 'Tabloide comercial', 'Combo promocional', 'CRM e segmentação', 'Simulador de volume e margem'], 'exemplo': 'Para o São João, uma rede planeja ações em milho, leite de coco, amendoim, flocão e bebidas. O calendário considera negociação antecipada, abastecimento reforçado e exposição temática na entrada da loja.', 'riscos': ['Promover sem estoque suficiente.', 'Fazer desconto alto sem retorno em volume.', 'Não medir resultado pós-campanha.', 'Gerar sobra de produtos sazonais após o período.'], 'proxima': 'planograma'}, {'id': 'planograma', 'ordem': '08', 'titulo': 'Exposição e Planograma', 'subtitulo': 'Organizar a categoria no ponto de venda', 'icone': '🧱', 'cor': '#6366f1', 'resumo': 'É a etapa que define como os produtos serão apresentados na loja: espaço, sequência, altura, blocagem, comunicação visual, pontos extras e lógica de navegação do consumidor.', 'conceito': 'A exposição transforma a estratégia da categoria em experiência de compra. Um bom planograma facilita a escolha do cliente, melhora visibilidade dos itens relevantes, reduz ruptura aparente e aumenta venda por metro linear.', 'atividades': ['Definir espaço da categoria conforme venda, margem e papel estratégico.', 'Organizar produtos por segmento, marca, preço, tamanho ou missão de compra.', 'Criar planograma por formato ou cluster de loja.', 'Definir pontos extras, ilhas, pontas de gôndola e exposição sazonal.', 'Garantir etiquetas, comunicação visual e precificação corretas.', 'Auditar execução e aderência ao planograma.'], 'indicadores': ['Venda por metro linear', 'Ruptura de gôndola', 'Aderência ao planograma', 'Margem por espaço', 'Conversão da categoria', 'Share de exposição', 'Produtividade por ponto extra'], 'ferramentas': ['Planograma', 'Gerenciamento de espaço', 'Mapa de loja', 'Árvore de decisão do shopper', 'Auditoria de gôndola', 'Fotos de execução'], 'exemplo': 'Na categoria Biscoitos, a loja organiza por segmento: recheados, salgados, integrais, infantis e premium. Os itens líderes ficam em altura de maior visibilidade e os lançamentos recebem pontos extras temporários.', 'riscos': ['Exposição sem lógica para o consumidor.', 'Espaço definido por negociação e não por desempenho.', 'Produto com estoque, mas sem presença adequada em gôndola.', 'Planograma criado, mas não executado pela loja.'], 'proxima': 'execucao'}, {'id': 'execucao', 'ordem': '09', 'titulo': 'Execução em Loja', 'subtitulo': 'Garantir que a estratégia aconteça na operação real', 'icone': '🏬', 'cor': '#ec4899', 'resumo': 'É a etapa que transforma decisões comerciais em prática: abastecimento, preço correto, exposição, promoção, reposição, comunicação e atendimento no ponto de venda.', 'conceito': 'A gestão de categorias só gera resultado quando é bem executada na loja. Muitas estratégias falham não por erro de análise, mas por falha operacional: produto sem etiqueta, ruptura, exposição incorreta, preço divergente ou promoção sem abastecimento.', 'atividades': ['Garantir abastecimento da gôndola e reposição contínua.', 'Conferir preço, etiqueta e comunicação promocional.', 'Executar planograma e pontos extras.', 'Acompanhar ruptura e acionar reposição.', 'Treinar equipe de loja sobre prioridades da categoria.', 'Auditar execução e corrigir desvios rapidamente.'], 'indicadores': ['Ruptura de gôndola', 'Preço divergente', 'Execução de promoção', 'Aderência ao planograma', 'Tempo de reposição', 'Venda diária', 'Checklist de loja'], 'ferramentas': ['Checklist operacional', 'Auditoria de loja', 'Aplicativo de execução', 'Rotina de abastecimento', 'Gestão visual', 'Relatório de ruptura'], 'exemplo': 'Durante uma campanha de cervejas, a loja acompanha diariamente estoque, ponta de gôndola, geladeira, preço, comunicação visual e reposição. Isso evita que a promoção exista no tabloide, mas não apareça para o cliente.', 'riscos': ['Estratégia definida na matriz e não executada na loja.', 'Promoções sem comunicação clara.', 'Equipe operacional sem treinamento.', 'Falta de rotina para corrigir ruptura e preço errado.'], 'proxima': 'monitoramento'}, {'id': 'monitoramento', 'ordem': '10', 'titulo': 'Monitoramento e Melhoria Contínua', 'subtitulo': 'Medir resultados, corrigir desvios e reiniciar o ciclo', 'icone': '📈', 'cor': '#84cc16', 'resumo': 'É a etapa de acompanhamento dos resultados da categoria, comparação com metas, identificação de desvios, aprendizado e revisão das decisões de sortimento, preço, promoção, exposição e abastecimento.', 'conceito': 'Gestão de categorias é um ciclo contínuo. Depois de executar, é necessário medir o resultado e entender o que funcionou, o que não funcionou e o que deve ser ajustado. Essa etapa conecta dados de venda, margem, ruptura, estoque, promoção e execução para melhorar continuamente a categoria.', 'atividades': ['Acompanhar indicadores semanais, mensais e por campanha.', 'Comparar resultado real versus meta.', 'Avaliar impacto de mudanças de preço, sortimento e exposição.', 'Identificar causas de ruptura, queda de venda ou perda de margem.', 'Criar plano de ação corretivo.', 'Revisar estratégia e reiniciar o ciclo de gestão da categoria.'], 'indicadores': ['Venda versus meta', 'Margem versus meta', 'Ruptura', 'Giro e cobertura', 'ROI promocional', 'Aderência ao plano', 'Evolução por categoria'], 'ferramentas': ['Dashboard gerencial', 'PDCA', 'Reunião de performance', 'Análise pós-promoção', 'Plano de ação 5W2H', 'Relatório de exceções'], 'exemplo': 'Após uma mudança de sortimento em Higiene Oral, a empresa acompanha por 60 dias venda, margem, ruptura e reclamações. Os dados mostram melhora na margem, mas queda em volume, levando a ajustes no mix de entrada.', 'riscos': ['Fazer mudanças e não medir o resultado.', 'Acompanhar apenas venda e ignorar margem, estoque e ruptura.', 'Não transformar dados em plano de ação.', 'Repetir promoções ruins por falta de análise pós-evento.'], 'proxima': 'definicao_categoria'}]

STAGE_BY_ID = {stage["id"]: stage for stage in STAGES}

BASE_TEMPLATE = """
<!doctype html>
<html lang="pt-br">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ title }} | Gestão de Categorias Interativa</title>
    <style>
        :root {
            --bg: #0f172a;
            --panel: #111827;
            --card: #ffffff;
            --muted: #64748b;
            --text: #0f172a;
            --soft: #f8fafc;
            --line: #e2e8f0;
        }
        * { box-sizing: border-box; }
        body {
            margin: 0;
            font-family: Inter, Arial, Helvetica, sans-serif;
            background: linear-gradient(135deg, #111827 0%, #172554 48%, #0f172a 100%);
            color: var(--text);
        }
        a { color: inherit; text-decoration: none; }
        .topbar {
            position: sticky;
            top: 0;
            z-index: 10;
            backdrop-filter: blur(14px);
            background: rgba(15, 23, 42, .82);
            border-bottom: 1px solid rgba(255,255,255,.10);
        }
        .nav {
            max-width: 1220px;
            margin: 0 auto;
            padding: 14px 22px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
        }
        .brand {
            display: flex;
            align-items: center;
            gap: 10px;
            color: white;
            font-weight: 850;
            letter-spacing: -.02em;
            white-space: nowrap;
        }
        .brand-mark {
            width: 38px;
            height: 38px;
            border-radius: 13px;
            background: linear-gradient(135deg, #f97316, #0ea5e9);
            display: grid;
            place-items: center;
            box-shadow: 0 12px 35px rgba(14,165,233,.28);
        }
        .nav-links {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
            justify-content: flex-end;
        }
        .nav-links a {
            color: #e5e7eb;
            font-size: 12px;
            padding: 7px 9px;
            border-radius: 999px;
            border: 1px solid rgba(255,255,255,.09);
        }
        .nav-links a:hover {
            background: rgba(249,115,22,.18);
            border-color: rgba(249,115,22,.6);
        }
        .hero {
            max-width: 1220px;
            margin: 0 auto;
            padding: 56px 22px 26px;
            color: white;
        }
        .eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 8px 12px;
            border: 1px solid rgba(255,255,255,.14);
            border-radius: 999px;
            background: rgba(255,255,255,.06);
            font-size: 13px;
            color: #bfdbfe;
            margin-bottom: 18px;
        }
        h1 {
            font-size: clamp(34px, 6vw, 70px);
            line-height: .98;
            margin: 0 0 20px;
            letter-spacing: -.055em;
        }
        .hero p {
            max-width: 860px;
            color: #cbd5e1;
            font-size: 18px;
            line-height: 1.65;
            margin: 0;
        }
        .container {
            max-width: 1220px;
            margin: 0 auto;
            padding: 22px;
        }
        .panel {
            background: rgba(255,255,255,.97);
            border-radius: 28px;
            padding: 26px;
            box-shadow: 0 28px 90px rgba(2,6,23,.35);
            border: 1px solid rgba(255,255,255,.7);
        }
        .flow {
            display: grid;
            grid-template-columns: repeat(5, minmax(150px, 1fr));
            gap: 12px;
            align-items: stretch;
            margin: 10px 0 26px;
        }
        .stage-card {
            position: relative;
            background: white;
            border: 1px solid var(--line);
            border-radius: 22px;
            padding: 18px 14px;
            min-height: 165px;
            overflow: hidden;
            transition: .2s ease;
        }
        .stage-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 18px 38px rgba(15,23,42,.12);
            border-color: var(--accent);
        }
        .stage-card::before {
            content: "";
            position: absolute;
            inset: 0 0 auto 0;
            height: 5px;
            background: var(--accent);
        }
        .stage-number {
            font-size: 12px;
            color: var(--muted);
            font-weight: 850;
        }
        .stage-icon {
            font-size: 34px;
            margin: 16px 0 12px;
        }
        .stage-title {
            font-weight: 850;
            letter-spacing: -.03em;
            margin-bottom: 6px;
        }
        .stage-subtitle {
            color: var(--muted);
            font-size: 13px;
            line-height: 1.35;
        }
        .arrow-row {
            display: flex;
            justify-content: center;
            gap: 7px;
            flex-wrap: wrap;
            margin: 24px 0 0;
        }
        .pill {
            padding: 10px 13px;
            border-radius: 999px;
            background: #f1f5f9;
            border: 1px solid var(--line);
            color: #334155;
            font-size: 13px;
            font-weight: 750;
        }
        .section-title {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 14px;
            margin: 4px 0 18px;
        }
        .section-title h2 {
            margin: 0;
            font-size: 28px;
            letter-spacing: -.04em;
        }
        .hint {
            color: var(--muted);
            font-size: 14px;
        }
        .detail-grid {
            display: grid;
            grid-template-columns: 1.1fr .9fr;
            gap: 22px;
        }
        .detail-hero {
            background: linear-gradient(135deg, var(--accent), #111827);
            color: white;
            border-radius: 28px;
            padding: 28px;
            min-height: 330px;
            position: relative;
            overflow: hidden;
        }
        .detail-hero h1 {
            font-size: clamp(32px, 5vw, 58px);
            margin-top: 6px;
        }
        .detail-hero p {
            color: rgba(255,255,255,.88);
            max-width: 730px;
            line-height: 1.6;
        }
        .big-icon {
            position: absolute;
            right: 20px;
            bottom: 10px;
            font-size: 165px;
            opacity: .18;
        }
        .concept-card, .box {
            background: white;
            border: 1px solid var(--line);
            border-radius: 24px;
            padding: 22px;
        }
        .concept-card p {
            color: #334155;
            line-height: 1.75;
            margin: 0;
        }
        .boxes {
            display: grid;
            grid-template-columns: repeat(2, minmax(0,1fr));
            gap: 16px;
            margin-top: 18px;
        }
        .box h3 {
            margin: 0 0 12px;
            letter-spacing: -.03em;
        }
        ul {
            margin: 0;
            padding-left: 20px;
            color: #334155;
            line-height: 1.55;
        }
        li { margin: 7px 0; }
        .metric {
            display: inline-flex;
            margin: 4px;
            padding: 8px 10px;
            border-radius: 999px;
            background: #f8fafc;
            border: 1px solid var(--line);
            color: #334155;
            font-size: 13px;
            font-weight: 750;
        }
        .illustration {
            background: #f8fafc;
            border: 1px solid var(--line);
            border-radius: 28px;
            padding: 18px;
            min-height: 330px;
            display: grid;
            place-items: center;
        }
        .svg-wrap {
            width: 100%;
            max-width: 440px;
        }
        .example {
            border-left: 5px solid var(--accent);
            background: #fff7ed;
            padding: 16px 18px;
            border-radius: 18px;
            color: #334155;
            line-height: 1.65;
        }
        .actions {
            display: flex;
            justify-content: space-between;
            gap: 12px;
            margin-top: 20px;
            flex-wrap: wrap;
        }
        .btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            padding: 12px 16px;
            border-radius: 999px;
            font-weight: 850;
            border: 1px solid var(--line);
            background: white;
        }
        .btn.primary {
            background: var(--accent);
            color: white;
            border-color: var(--accent);
        }
        .footer {
            color: #94a3b8;
            text-align: center;
            padding: 30px 22px 44px;
            font-size: 13px;
        }
        @media (max-width: 1100px) {
            .flow { grid-template-columns: repeat(2, minmax(0,1fr)); }
            .detail-grid { grid-template-columns: 1fr; }
            .boxes { grid-template-columns: 1fr; }
        }
        @media (max-width: 600px) {
            .flow { grid-template-columns: 1fr; }
            .nav { align-items: flex-start; flex-direction: column; }
            .nav-links { justify-content: flex-start; }
            .panel { padding: 18px; border-radius: 22px; }
        }
    </style>
</head>
<body>
    <header class="topbar">
        <nav class="nav">
            <a class="brand" href="{{ url_for('index') }}">
                <span class="brand-mark">🛒</span>
                <span>Gestão de Categorias</span>
            </a>
            <div class="nav-links">
                {% for s in stages %}
                    <a href="{{ url_for('stage_detail', stage_id=s.id) }}">{{ s.ordem }}. {{ s.titulo }}</a>
                {% endfor %}
            </div>
        </nav>
    </header>
    {{ body|safe }}
    <footer class="footer">
        Aplicação educacional em Python/Flask para estudo das etapas da gestão de categorias no varejo.
    </footer>
</body>
</html>
"""

def render_page(title, body):
    return render_template_string(BASE_TEMPLATE, title=title, body=body, stages=STAGES)

def category_svg(stage=None):
    accent = stage["cor"] if stage else "#f97316"
    label = stage["titulo"] if stage else "Gestão de Categorias"
    icon = stage["icone"] if stage else "🛒"
    return f"""
    <div class="svg-wrap">
    <svg viewBox="0 0 640 430" width="100%" role="img" aria-label="Ilustração da etapa {label}">
        <defs>
            <linearGradient id="g" x1="0" x2="1">
                <stop offset="0%" stop-color="{accent}"/>
                <stop offset="100%" stop-color="#111827"/>
            </linearGradient>
            <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
                <feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#0f172a" flood-opacity=".18"/>
            </filter>
        </defs>
        <rect x="24" y="24" width="592" height="370" rx="34" fill="#ffffff" filter="url(#shadow)"/>
        <rect x="76" y="108" width="488" height="208" rx="22" fill="#f8fafc" stroke="#e2e8f0"/>
        <line x1="76" y1="172" x2="564" y2="172" stroke="#e2e8f0" stroke-width="3"/>
        <line x1="76" y1="236" x2="564" y2="236" stroke="#e2e8f0" stroke-width="3"/>
        <line x1="198" y1="108" x2="198" y2="316" stroke="#e2e8f0" stroke-width="3"/>
        <line x1="320" y1="108" x2="320" y2="316" stroke="#e2e8f0" stroke-width="3"/>
        <line x1="442" y1="108" x2="442" y2="316" stroke="#e2e8f0" stroke-width="3"/>
        <rect x="94" y="126" width="84" height="28" rx="9" fill="{accent}" opacity=".22"/>
        <rect x="216" y="126" width="84" height="28" rx="9" fill="{accent}" opacity=".42"/>
        <rect x="338" y="126" width="84" height="28" rx="9" fill="{accent}" opacity=".22"/>
        <rect x="460" y="126" width="84" height="28" rx="9" fill="{accent}" opacity=".42"/>
        <rect x="94" y="190" width="84" height="28" rx="9" fill="{accent}" opacity=".42"/>
        <rect x="216" y="190" width="84" height="28" rx="9" fill="{accent}" opacity=".22"/>
        <rect x="338" y="190" width="84" height="28" rx="9" fill="{accent}" opacity=".42"/>
        <rect x="460" y="190" width="84" height="28" rx="9" fill="{accent}" opacity=".22"/>
        <rect x="94" y="254" width="84" height="28" rx="9" fill="{accent}" opacity=".22"/>
        <rect x="216" y="254" width="84" height="28" rx="9" fill="{accent}" opacity=".42"/>
        <rect x="338" y="254" width="84" height="28" rx="9" fill="{accent}" opacity=".22"/>
        <rect x="460" y="254" width="84" height="28" rx="9" fill="{accent}" opacity=".42"/>
        <circle cx="130" cy="78" r="34" fill="{accent}" opacity=".18"/>
        <text x="130" y="90" text-anchor="middle" font-size="42">{icon}</text>
        <rect x="156" y="336" width="328" height="44" rx="22" fill="#0f172a"/>
        <text x="320" y="365" text-anchor="middle" font-size="18" font-family="Arial" font-weight="700" fill="#ffffff">{label}</text>
        <path d="M506 70 C544 90, 568 126, 574 168" fill="none" stroke="url(#g)" stroke-width="12" stroke-linecap="round"/>
        <path d="M572 169 l-20 -15 M572 169 l12 -22" fill="none" stroke="url(#g)" stroke-width="8" stroke-linecap="round"/>
    </svg>
    </div>
    """

@app.route("/")
def index():
    body = render_template_string("""
    <section class="hero">
        <div class="eyebrow">Mapa interativo • gestão de categorias no varejo</div>
        <h1>Gestão de Categorias Interativa</h1>
        <p>
            Explore o ciclo completo da gestão de categorias: definição, papel estratégico, diagnóstico, estratégia,
            sortimento, precificação, promoção, exposição, execução em loja e monitoramento. Cada card funciona como
            um hiperlink para uma página detalhada.
        </p>
    </section>

    <main class="container">
        <section class="panel">
            <div class="section-title">
                <h2>Fluxo da gestão de categorias</h2>
                <span class="hint">Clique nos cards abaixo</span>
            </div>

            <div class="flow">
                {% for s in stages %}
                <a class="stage-card" style="--accent: {{ s.cor }};" href="{{ url_for('stage_detail', stage_id=s.id) }}">
                    <div class="stage-number">ETAPA {{ s.ordem }}</div>
                    <div class="stage-icon">{{ s.icone }}</div>
                    <div class="stage-title">{{ s.titulo }}</div>
                    <div class="stage-subtitle">{{ s.subtitulo }}</div>
                </a>
                {% endfor %}
            </div>

            <div class="illustration">
                {{ svg|safe }}
            </div>

            <div class="arrow-row">
                {% for s in stages %}
                    <span class="pill">{{ s.icone }} {{ s.titulo }}</span>
                    {% if not loop.last %}<span class="pill">→</span>{% endif %}
                {% endfor %}
            </div>
        </section>
    </main>
    """, stages=STAGES, svg=category_svg())
    return render_page("Início", body)

@app.route("/etapa/<stage_id>")
def stage_detail(stage_id):
    stage = STAGE_BY_ID.get(stage_id)
    if not stage:
        abort(404)

    previous_index = (STAGES.index(stage) - 1) % len(STAGES)
    next_stage = STAGE_BY_ID[stage["proxima"]]
    prev_stage = STAGES[previous_index]

    body = render_template_string("""
    <main class="container">
        <section class="detail-grid">
            <div class="detail-hero" style="--accent: {{ stage.cor }};">
                <div class="eyebrow">Etapa {{ stage.ordem }} da gestão de categorias</div>
                <h1>{{ stage.titulo }}</h1>
                <p>{{ stage.resumo }}</p>
                <div class="big-icon">{{ stage.icone }}</div>
            </div>
            <div class="illustration">
                {{ svg|safe }}
            </div>
        </section>

        <section class="panel" style="margin-top: 22px; --accent: {{ stage.cor }};">
            <div class="section-title">
                <h2>Conceito e detalhamento</h2>
                <span class="hint">{{ stage.subtitulo }}</span>
            </div>

            <div class="concept-card">
                <p>{{ stage.conceito }}</p>
            </div>

            <div class="boxes">
                <div class="box">
                    <h3>Principais atividades</h3>
                    <ul>
                        {% for item in stage.atividades %}
                        <li>{{ item }}</li>
                        {% endfor %}
                    </ul>
                </div>

                <div class="box">
                    <h3>Indicadores importantes</h3>
                    <div>
                        {% for item in stage.indicadores %}
                        <span class="metric">{{ item }}</span>
                        {% endfor %}
                    </div>
                </div>

                <div class="box">
                    <h3>Ferramentas e métodos</h3>
                    <ul>
                        {% for item in stage.ferramentas %}
                        <li>{{ item }}</li>
                        {% endfor %}
                    </ul>
                </div>

                <div class="box">
                    <h3>Riscos comuns</h3>
                    <ul>
                        {% for item in stage.riscos %}
                        <li>{{ item }}</li>
                        {% endfor %}
                    </ul>
                </div>
            </div>

            <div class="box" style="margin-top: 16px;">
                <h3>Exemplo prático</h3>
                <div class="example">{{ stage.exemplo }}</div>
            </div>

            <div class="actions">
                <a class="btn" href="{{ url_for('stage_detail', stage_id=prev_stage.id) }}">← {{ prev_stage.titulo }}</a>
                <a class="btn" href="{{ url_for('index') }}">Voltar ao mapa</a>
                <a class="btn primary" style="--accent: {{ next_stage.cor }};" href="{{ url_for('stage_detail', stage_id=next_stage.id) }}">{{ next_stage.titulo }} →</a>
            </div>
        </section>
    </main>
    """, stage=stage, next_stage=next_stage, prev_stage=prev_stage, svg=category_svg(stage))
    return render_page(stage["titulo"], body)

if __name__ == "__main__":
    app.run(debug=True)
