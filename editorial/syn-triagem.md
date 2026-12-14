# Triagem editorial SYN · 13/12/2026

Base do banco 9e452d4. O CSV registra uma linha por ID ativo de estudo.
A coluna grupo distingue os 431 IDs iniciais dos 959 acrescentados. A
triagem não equivale a uma aprovação editorial individual. Nenhuma resposta
foi trocada e nenhum simulado ou item legado foi editado.

## Leitura do CSV

As colunas de enunciado, A a D e explicação medem a similaridade de cosseno
PT/EN por posição no modelo multilingual-e5-small quantizado, executado
localmente com o prefixo query. Os valores descrevem a base anterior às
correções. Não representam probabilidades de acerto. Os sinais servem para
ordenar a leitura e não fazem parte das guardas de CI.

- Tradução quando algum campo fica abaixo de 0,83. Ordem quando uma das
  outras 23 permutações aumenta a soma das quatro similaridades em mais de
  0,01. Comparar enunciado, opções e explicação antes de editar.
- Margem é a similaridade entre explicação e resposta indicada menos a maior
  similaridade com um distrator. Sinalizar se ambas forem menores que −0,02.
  Uma explicação pode refutar um distrator e repetir termos dele.
- Diferença LO compara o objetivo registrado com a melhor aproximação entre
  os objetivos identificados no banco da prova. Usa a primeira linha do
  objetivo extraída do PDF e o conjunto enunciado, resposta e explicação EN.
  Sinalizar diferença acima de 0,03. Linhas incompletas do PDF e objetivos
  sem código limitam esse indicador. Campo vazio indica comparação indisponível.
- Metadados sinaliza divergência de código explícito entre banco e título.
  A consulta da ASQ permanece com restrição de acesso automatizado.

## Resultado e critérios de revisão

1.185 itens sem alerta automático, 136 inconclusivos e 69 com alteração
proposta. Os 111 URLs migrados no PR #14 são uma dimensão independente.
Para encerrar a revisão, consultar o trecho completo do syllabus, testar
alternativas e refutar distratores em ambos os idiomas. Registrar a decisão
individual antes de considerar um item aprovado.

O lote altera 60 snapshots (57 apenas no título da referência), seis questões
bilíngues e 30 códigos de objetivo no consolidado. Há sobreposição entre os
grupos. Os capítulos 3 e 5 do CTFL distinguem atividades, papéis, tipos e
fatores de sucesso da revisão, assim como configuração e gestão de defeitos.
Em CT-AI, os ajustes abrangem tipos de IA, separação de dados, recall,
oráculos, níveis de teste, viés, rótulos e implantação canário ou sombra.
Em ch5-58 a matriz passou a ser explícita para evitar atribuir uma prioridade
universal ao valor 5. A ordem canônica e os índices de resposta foram mantidos.

Antes da sincronização do lote, concluir a ingestão da rodada de URLs no
Hub. A revisão do banco e o merge do PR de sincronização são etapas separadas.
