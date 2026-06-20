# PRD – Seu Destino Ideal

## 1. Nome do Projeto
Seu Destino Ideal

## 2. Resumo
Este projeto será um aplicativo web desenvolvido em Python + Streamlit que recomenda destinos turísticos personalizados com base nas preferências do usuário.

O usuário poderá selecionar interesses, informar orçamento, moeda, quantidade de dias da viagem e adicionar preferências específicas em texto livre. Utilizando IA e informações obtidas por APIs de turismo, o sistema recomendará os 3 destinos mais compatíveis, apresentando imagens, descrições, custos estimados e informações úteis para planejamento da viagem.

---

## 3. Problema
Muitas pessoas têm dificuldade em escolher um destino turístico por existirem inúmeras opções disponíveis. Além disso, nem sempre os destinos encontrados combinam com os interesses, orçamento ou estilo de viagem do usuário.

O aplicativo busca resolver esse problema oferecendo recomendações personalizadas e explicáveis.

---

## 4. Público-Alvo

| Usuário | Necessidade |
|----------|-------------|
| Turistas | Descobrir destinos compatíveis com seus interesses |
| Famílias | Encontrar opções adequadas para viagens em grupo |
| Casais | Encontrar destinos românticos |
| Grupos de amigos | Encontrar experiências compatíveis com o grupo |
| Avaliadores do TCC | Ver a aplicação de Python, Streamlit, IA e banco de dados |

---

## 5. Objetivo Principal
Criar um aplicativo online em Streamlit capaz de recomendar destinos turísticos personalizados com base nas preferências, orçamento e duração da viagem do usuário.

---

## 6. Funcionalidades

| Prioridade | Funcionalidade | Descrição |
|------------|---------------|-----------|
| Alta | Seleção de interesses | Usuário escolhe até 5 interesses |
| Alta | Campo de preferências | Permite informar preferências específicas |
| Alta | Definição de orçamento | Valor personalizado com moeda |
| Alta | Quantidade de dias | Usuário informa a duração da viagem |
| Alta | Filtro de região | Seleção opcional de continente ou região |
| Alta | IA para recomendação | Geração dos destinos mais compatíveis |
| Alta | Top 3 destinos | Exibição das três melhores opções |
| Alta | Pontuação de compatibilidade | Nota de 0 a 100 para cada destino |
| Média | Exibição de imagens | Mostrar imagem do destino |
| Média | Informações turísticas | Melhor época, segurança e descrição |
| Média | Estimativa de gastos | Hospedagem, passagens e passeios |
| Média | Histórico de consultas | Salvar recomendações em SQLite |

---

## 7. Fora do Escopo

| Item | Motivo |
|--------|--------|
| Login de usuários | Não necessário para o MVP |
| Compra de passagens | Fora do objetivo principal |
| Reserva de hotéis | Fora do objetivo principal |
| Pagamentos online | Não agrega ao MVP |
| Aplicativo mobile nativo | Projeto focado em Streamlit |
| Planejamento completo da viagem | Apenas informações básicas |

---

## 8. Fluxo do Usuário

1. Usuário acessa o aplicativo.
2. Seleciona até 5 interesses.
3. Informa preferências específicas em texto.
4. Define orçamento e moeda.
5. Informa a quantidade de dias.
6. Seleciona uma região opcional.
7. Clica em "Buscar Destinos".
8. A IA processa as informações.
9. O sistema apresenta os 3 destinos mais compatíveis.
10. O resultado é salvo no histórico SQLite.

---

## 9. Rascunho da Interface

| Área | Elementos |
|--------|-----------|
| Cabeçalho | Nome do projeto e descrição |
| Barra lateral | Interesses, orçamento e filtros |
| Área principal | Preferências e botão de busca |
| Resultados | Cards dos destinos recomendados |
| Histórico | Consultas anteriores |
| Rodapé | Informações do projeto |

### Card do Destino
- Nome do destino
- País
- Breve descrição
- Compatibilidade de acordo com os requisitos
- Custo estimado

---

## 10. Dados Utilizados

| Dado | Origem |
|--------|---------|
| Interesses | Usuário |
| Preferências específicas | Usuário |
| Orçamento | Usuário |
| Dias da viagem | Usuário |
| Região desejada | Usuário |
| Dados turísticos | APIs de turismo |
| Recomendações | IA |
| Histórico | SQLite |

---

## 11. Regras de Recomendação

A pontuação será baseada principalmente em:

| Critério | Peso |
|-----------|------|
| Compatibilidade com interesses | 70% |
| Compatibilidade com orçamento | 30% |

### Faixas de Compatibilidade

| Pontuação | Resultado |
|------------|-----------|
| 80 a 100 | Alta compatibilidade |
| 50 a 79 | Compatibilidade média |
| 0 a 49 | Baixa compatibilidade |

---

## 12. Uso de IA

| Uso | Descrição |
|------|-----------|
| Interpretação das preferências | Compreender os interesses do usuário |
| Recomendações | Escolher os melhores destinos |
| Explicação das recomendações | Justificar os resultados |
| Resumo turístico | Gerar informações básicas sobre o local |
| Apoio ao desenvolvimento | Auxiliar na programação e testes |

---

## 13. Tecnologias

| Tecnologia | Uso |
|------------|-----|
| Python | Linguagem principal |
| Streamlit | Interface web |
| SQLite | Armazenamento do histórico |
| Pandas | Manipulação de dados |
| Requests | Consumo de APIs |
| APIs de turismo | Dados dos destinos |
| IA Generativa | Recomendações |
| Git | Controle de versão |
| Streamlit Cloud | Publicação online |

---

## 14. Critérios de Sucesso

- Aplicação publicada no Streamlit Cloud.
- Usuário consegue informar preferências.
- Sistema recomenda 3 destinos.
- IA gera recomendações coerentes.
- Sistema apresenta imagens e informações básicas.
- Estimativa de gastos é exibida.
- Histórico é salvo em SQLite.
- Aluno consegue explicar o funcionamento do sistema.

---

## 15. Entrega Esperada

| Entrega | Obrigatório |
|----------|------------|
| PRD | Sim |
| Código Python | Sim |
| Aplicação Streamlit | Sim |
| Banco SQLite | Sim |
| Integração com IA | Sim |
| Uso de APIs | Sim |
| Deploy no Streamlit Cloud | Sim |
| Git | Sim |

---

## 16. Versão MVP

A versão mínima aceitável deverá possuir:

- Seleção de interesses.
- Campo de preferências específicas.
- Orçamento e moeda.
- Quantidade de dias.
- Filtro opcional de região.
- Integração com IA.
- Recomendação de Top 3 destinos.
- Exibição de imagens.
- Exibição de custos estimados.
- Pontuação de compatibilidade.
- Histórico em SQLite.
- Publicação no Streamlit Cloud.

### Prioridade

Primeiro desenvolver o MVP funcional. Recursos extras somente após a conclusão completa das funcionalidades principais.
