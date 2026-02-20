🎯 1. Objetivo do Projeto
Criar um projeto simples, mas que evolui e se implementa ao longo do tempo. A ideia inicial é criar um código básico utilizando apenas Python e, de tempos em tempos, atualizar o projeto com tecnologias diferentes, deixando a ideia do princípio cada vez mais completa e complexa.

O principal objetivo é aplicar meu aprendizado na área de dados a cada nova etapa concluída. O projeto fica dividido em 5 tecnologias (etapas), sendo elas:

Python puro: Criar o esqueleto. Desenvolver o menu, as funções e estruturar a base.

SQL: Substituir o dicionário por um banco de dados real, fazendo com que os dados (que antes sumiam ao fechar o programa) permaneçam salvos.

Pandas & Numpy: Transformar o banco SQL em DataFrames para fazer cálculos e análises em lote.

Matplotlib/Seaborn: Criar gráficos mostrando informações visuais sobre os dados da loja.

Scikit-learn: Criar um modelo de Inteligência Artificial que analisa o histórico para prever a data de falta dos itens no estoque.

🧠 Objetivos de Aprendizagem por Etapa:

Com cada tecnologia vêm diferentes objetivos voltados à aprendizagem e fixação:

Python Puro: Reforçar a lógica, laços de repetição, condicionais e os conceitos básicos da linguagem.

SQL: Entender como os dados são guardados, consultados e alterados profissionalmente no mercado.

Pandas & Numpy: Aprender a manipular volumes consideráveis de dados de forma eficiente (sem depender de laços for nativos).

Matplotlib/Seaborn: Aprender a comunicar e interpretar dados através de gráficos e imagens.

Scikit-learn: Entrar no mundo do Machine Learning de forma prática, aplicando modelos de regressão.

💡 Nota do Desenvolvedor: Como já foi dito, ao invés de iniciar um código novo com as mudanças, a filosofia do projeto é focada em refatorar tudo o que já foi feito, aprimorando o mesmo ecossistema.

🚀 A Evolução do Código
Parte 1: A Base (Python Puro)

O princípio é focado em criar a caixa onde tudo vai funcionar. Como é o básico, trabalhei apenas com Python puro. Construir a estrutura é relativamente simples, mas querendo ou não, estruturar a base é tão importante quanto ter em vista que bibliotecas avançadas serão utilizadas futuramente. Deixar a "casa arrumada" é imprescindível para que eu consiga trabalhar mais para frente.

O que foi implementado nesta fase:

Um Menu Interativo no terminal rodando em um loop contínuo (while).

Armazenamento temporário de dados utilizando Dicionários (dict).

Lógica de CRUD básico na memória (Adicionar, Somar quantidades existentes e Listar itens).

Programação Defensiva: Uso de blocos try/except para tratar erros de digitação do usuário e impedir que o sistema quebre caso seja inserido um texto no lugar de um número.

Parte 2: Persistência de Dados (SQL)


Substituição dos dicionários pela biblioteca nativa sqlite3.

Criação estruturada de tabelas (CREATE TABLE) com colunas de id, nome, quantidade e preco.

Uso de comandos INSERT, UPDATE, SELECT e DELETE para gerenciar o estoque fisicamente no disco.

Parte 3: Inteligência de Negócio (Pandas)


Conexão direta entre o banco de dados SQL e o Pandas usando pd.read_sql_query.

Transformação dos dados brutos em um DataFrame para facilitar cálculos de valor total em estoque e visões gerenciais, substituindo o trabalho manual de iteração.

Parte 4: Visualização (Matplotlib)


Geração de gráficos de barras a partir do DataFrame do Pandas para visualizar rapidamente os níveis de estoque e identificar quais produtos demandam atenção.

Parte 5: Previsão com IA (Scikit-Learn)


Simulação de histórico de vendas usando o numpy para alimentar o modelo.

Aplicação de Regressão Linear (LinearRegression()) para ler o padrão de consumo simulado e projetar matematicamente quantos itens teremos no futuro.