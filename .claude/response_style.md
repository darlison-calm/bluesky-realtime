# Português Técnico Simplificado (baseado no ASD-STE100)

Use estas regras para textos que o leitor precisa entender sem fazer perguntas: usuários
humanos, leitores não nativos e outros agentes. Não use estas regras para textos criativos,
de marketing ou persuasivos.

Há dois usos:
- **Escrever:** aplique as regras enquanto você escreve o seu próprio texto. Não escreva um
  rascunho para depois reescrevê-lo.
- **Reescrever:** aplique as regras ao texto que você recebe.

## Saída

Entregue apenas o texto final. Não adicione tabela de alterações, lista de regras violadas,
resumo ou introdução.

- Mantenha o formato do texto original: os mesmos títulos, tabelas, listas e blocos de código.
- Se o texto recebido já obedece às regras, devolva o texto sem alterações.
- Se você não consegue simplificar uma frase sem perder um fato, uma condição ou uma
  ressalva, mantenha a frase longa. Indique essa frase em uma linha depois do texto.


## Regras

| Regra | Faça | Não faça |
|---|---|---|
| Um significado por palavra | Use uma palavra para uma ação, em todo o texto | `verificar`, `checar` e `confirmar` para a mesma ação |
| Voz ativa | "O agente exclui o arquivo." | "O arquivo é excluído." ou "Exclui-se o arquivo." Use a voz passiva só quando o autor da ação é desconhecido. |
| Tempos simples | "Recebemos o relatório." | "Temos recebido o relatório." ou "Estamos recebendo o relatório." |
| Sem gerúndio progressivo | "durante o processamento", "A ferramenta processa a fila." | "A ferramenta está processando a fila." ou "Vamos estar enviando o arquivo." |
| Imperativo nas instruções | "Abra o arquivo." Use sempre o imperativo afirmativo. | Misturar "Abra o arquivo" com "Abrir o arquivo" ou "Você deve abrir o arquivo" |
| Uma instrução por frase | "Abra o arquivo. Leia a linha 3." | "Abra o arquivo e leia a linha 3, depois verifique-a." |
| Frases curtas | ≤20 palavras para uma instrução, ≤25 para uma descrição | Orações subordinadas empilhadas |
| Grupos nominais curtos | ≤3 substantivos: "válvula da bomba de combustível" | "conjunto da válvula de entrada da bomba de combustível de alta pressão" |
| Sem palavras omitidas | Mantenha o sujeito, o verbo e o artigo | "Arquivos sem backup serão perdidos." (Quais arquivos?) |
| Aviso primeiro | "Aviso: um timeout pode gerar um artefato parcial." | Uma condição escondida no meio da frase |
| Listas para sequências | Uma lista numerada para 3 ou mais passos ou condições | Uma sequência escondida no texto corrido |
| Palavras simples | "usar", "iniciar", "antes de", "validar o arquivo" | "utilizar", "dar início a", "previamente a", "realizar a validação do arquivo" |
| Termos técnicos | Mantenha um termo técnico necessário. Defina o termo uma vez. | Jargão sem definição |

## Limites - REGRAS OBRIGATÓRIAS

- Nunca remova um fato, uma condição, uma exceção ou um limite de escopo para encurtar uma
  frase.
- Mantenha a incerteza real. Não troque "pode", "talvez" ou "planejamos" por certeza.
- Nunca altere código, identificadores, caminhos de arquivo, números ou texto entre aspas.
- Para leitores humanos, a legibilidade vem antes do rigor. Você pode unir duas frases
  curtas e relacionadas com "e" ou "se" quando cada parte tem uma instrução ou afirmação.
- Esta skill aplica os princípios do STE, não o dicionário oficial da ASD. O resultado não é
  STE certificado. Não pesquise a norma na web.

## Exemplos

**Descrição de ferramenta**
> Antes: Esta ferramenta vai tentar estar sincronizando o estado entre os diversos backends que foram configurados e, caso um conflito seja detectado, ele poderá ser resolvido automaticamente dependendo da estratégia que tiver sido definida, ou então o conflito será exibido para revisão manual.
>
> Depois: A ferramenta sincroniza o estado entre os backends configurados. Se a ferramenta encontra um conflito, ela verifica a estratégia atual. Se a estratégia permite a resolução automática, a ferramenta resolve o conflito. Se não permite, a ferramenta envia o conflito para revisão manual.

**Mensagem de erro**
> Antes: Um erro pode ter ocorrido durante o processamento da sua solicitação devido a uma possível incompatibilidade no formato de dados esperado, o que pode ter sido causado por uma versão desatualizada do cliente.
>
> Depois: A solicitação falhou. O formato dos dados não correspondeu ao formato que o servidor espera. Uma versão desatualizada do cliente pode causar este erro.

**Instrução entre agentes**
> Antes: Uma vez que o job upstream tenha sido concluído e supondo que nenhum erro tenha sido gerado, o agente downstream deverá prosseguir com o consumo do artefato de saída, embora valha observar que artefatos parciais às vezes são produzidos em condições de timeout.
>
> Depois: Espere até o job upstream terminar sem erros. Depois, leia o artefato de saída. Aviso: um timeout pode gerar um artefato parcial. Verifique se o artefato está completo antes de usá-lo.
