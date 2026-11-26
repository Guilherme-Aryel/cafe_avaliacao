# Especificacao de Requisitos

## 1. Visao geral

### 1.1 Objetivo

O sistema The Coffee centraliza operacoes de uma cafeteria em uma interface de linha de comando (CLI). O projeto permite autenticar usuarios, separar permissoes por perfil e administrar o catalogo e o estoque de produtos.

### 1.2 Escopo

O escopo atualmente implementado compreende autenticacao de usuarios, administracao de contas, consulta e manutencao de produtos, controle de estoque e consulta de notificacoes.

### 1.3 Perfis de usuario

| Perfil | Descricao |
|---|---|
| Usuario | Pode autenticar-se, sair da conta, consultar produtos e visualizar suas notificacoes. |
| Administrador | Possui todas as capacidades de usuario e pode administrar contas e produtos. |

## 2. Requisitos funcionais implementados

### RF-001 - Cadastro de usuario
- **Descricao:** O sistema deve permitir cadastrar um usuario informando nome de usuario, email e senha.
- **Prioridade:** Essencial
- **Origem:** Usuario
- **Criterios de aceite:**
  - Dado um nome de usuario nao vazio, um email valido e uma senha nao vazia, o sistema registra o usuario com o perfil `user`.
  - O usuario cadastrado fica persistido no arquivo `data/users.json`.
  - O sistema deve confirmar o cadastro ao usuario.

### RF-002 - Cadastro automatico durante o primeiro login
- **Descricao:** Ao iniciar o sistema, o login deve ser obrigatorio e o sistema pode oferecer o cadastro quando o usuario ainda nao existir.
- **Prioridade:** Essencial
- **Origem:** Usuario
- **Criterios de aceite:**
  - O sistema solicita nome de usuario, email e senha antes de abrir o menu principal.
  - Se o usuario nao existir, o sistema pergunta se deseja realiza-lo.
  - Ao confirmar o cadastro, o usuario passa a ser considerado autenticado.

### RF-003 - Login de usuario
- **Descricao:** O sistema deve autenticar usuarios por nome de usuario e senha.
- **Prioridade:** Essencial
- **Origem:** Usuario
- **Criterios de aceite:**
  - O sistema aceita o login somente quando o nome de usuario existe e a senha informada corresponde ao registro.
  - O usuario autenticado fica identificado no usuario atual da sessao.
  - O nome do usuario autenticado e o perfil aparecem no titulo do menu principal.
  - O sistema registra uma notificacao de sucesso ou tentativa de acesso.

### RF-004 - Logout
- **Descricao:** O sistema deve permitir que o usuario saia da conta atual.
- **Prioridade:** Essencial
- **Origem:** Usuario
- **Criterios de aceite:**
  - A interface pede confirmacao antes de encerrar a sessao.
  - Ao confirmar, o usuario deixa de estar autenticado.

### RF-005 - Controle de acesso por perfil
- **Descricao:** O sistema deve restringir interfaces conforme o perfil do usuario autenticado.
- **Prioridade:** Essencial
- **Origem:** Administrador
- **Criterios de aceite:**
  - Interfaces de administracao aceitam somente perfis `admin`.
  - Interfaces de produtos aceitam somente perfis `admin`.
  - Interfaces de autenticacao, compra e notificacoes aceitam perfis `admin` e `user`.
  - Acesso a uma interface nao autorizada informa que o acesso foi negado.

### RF-006 - Promocao de usuario
- **Descricao:** Um administrador deve poder promover um usuario ao perfil `admin`.
- **Prioridade:** Importante
- **Origem:** Administrador
- **Criterios de aceite:**
  - O administrador fornece o nome de usuario.
  - O sistema confirma a promocao quando o usuario existe.
  - O sistema informa quando o usuario nao existe.

### RF-007 - Busca de usuario
- **Descricao:** Um administrador deve poder localizar um usuario pelo nome.
- **Prioridade:** Importante
- **Origem:** Administrador
- **Criterios de aceite:**
  - O administrador pode repetir a busca ate informar `cancel`.
  - Quando encontrado, o sistema apresenta nome de usuario e perfil.
  - Quando nao encontrado, o sistema informa que o usuario nao existe.

### RF-008 - Remocao de usuario
- **Descricao:** Um administrador deve poder remover outro usuario cadastrado.
- **Prioridade:** Essencial
- **Origem:** Administrador
- **Criterios de aceite:**
  - O administrador informa o nome do usuario e confirma a remocao.
  - O sistema exclui o usuario do arquivo de dados.
  - O sistema impede a remocao do unico administrador cadastrado.

### RF-009 - Cadastro de produto
- **Descricao:** Um administrador deve poder cadastrar um produto com codigo, nome e preco.
- **Prioridade:** Essencial
- **Origem:** Administrador
- **Criterios de aceite:**
  - Codigo e nome nao podem ficar vazios.
  - O codigo nao pode repetir um produto ja cadastrado.
  - O preco deve ser fornecido em formato numerico valido.
  - O produto criado inicia no estoque com quantidade zero.
  - O cadastro fica persistido em `data/products.json`.

### RF-010 - Consulta de produtos
- **Descricao:** O sistema deve listar os produtos cadastrados com codigo, nome, quantidade em estoque e preco.
- **Prioridade:** Essencial
- **Origem:** Cliente / Administrador
- **Criterios de aceite:**
  - Quando nao houver produtos, o sistema informa que nao existem produtos disponiveis.
  - A lista apresenta ate cinco produtos por pagina.
  - Os comandos `n`, `p` e `q` permitem avancar, voltar e sair da listagem.
  - O sistema informa quando nao existe pagina anterior ou seguinte.

### RF-011 - Alteracao de produto
- **Descricao:** Um administrador deve poder alterar o codigo, o nome ou o preco de um produto.
- **Prioridade:** Essencial
- **Origem:** Administrador
- **Criterios de aceite:**
  - O administrador localiza o produto pelo codigo atual.
  - O sistema permite encerrar a alteracao pelo comando `cancel`.
  - O codigo novo nao pode coincidir com um produto ja cadastrado.
  - A alteracao fica persistida em `data/products.json`.
  - O sistema registra eventos de modificacao em `data/products_registry.json`.

### RF-012 - Remocao de produto
- **Descricao:** Um administrador deve poder remover um produto cadastrado.
- **Prioridade:** Essencial
- **Origem:** Administrador
- **Criterios de aceite:**
  - O administrador informa o codigo do produto.
  - O sistema solicita confirmacao antes da remocao.
  - O produto e sua quantidade de estoque sao removidos dos dados persistidos.

### RF-013 - Gerenciamento de estoque
- **Descricao:** Um administrador deve poder aumentar o estoque ou definir uma nova quantidade.
- **Prioridade:** Essencial
- **Origem:** Administrador
- **Criterios de aceite:**
  - O administrador localiza o produto pelo codigo.
  - A quantidade deve ser um numero inteiro.
  - A opcao incrementar soma a quantidade atual.
  - A opcao definir substitui a quantidade atual.

### RF-014 - Consulta de notificacoes
- **Descricao:** Um usuario autenticado deve poder consultar suas notificacoes.
- **Prioridade:** Importante
- **Origem:** Usuario
- **Criterios de aceite:**
  - O sistema recupera os eventos associados ao identificador do usuario atual.
  - Cada notificacao apresenta data, hora e mensagem.
  - O sistema registra sucessos e tentativas de login.

### RF-015 - Persistencia em arquivos JSON
- **Descricao:** O sistema deve conservar usuarios, produtos, eventos de conta e historico de produtos em arquivos JSON.
- **Prioridade:** Essencial
- **Origem:** Regra de negocio
- **Criterios de aceite:**
  - Usuarios sao armazenados em `data/users.json`.
  - Produtos e estoque sao armazenados em `data/products.json`.
  - Eventos de usuarios sao armazenados em `data/events.json`.
  - Eventos de cadastro e modificacao de produtos sao armazenados em `data/products_registry.json`.

## 3. Regras de negocio implementadas

### RN-001 - Validacao de email
- **Regra:** O email deve conter exatamente um `@`, partes locais e de dominio validas e subdominios nao vazios.
- **Exemplo ou consequencia:** Emails fora desse formato sao rejeitados antes do cadastro.

### RN-002 - Valores monetarios nao negativos
- **Regra:** Precos e valores em reais nao podem ser negativos.
- **Exemplo ou consequencia:** O sistema rejeita precos negativos ao converter valores informados em `BRLMoney`.

### RN-003 - Codigo e nome de produto obrigatorios
- **Regra:** Codigo e nome nao podem ser vazios.
- **Exemplo ou consequencia:** A criacao ou alteracao de dados invalidos gera uma mensagem de validacao.

### RN-004 - Protecao do ultimo administrador
- **Regra:** O sistema nao permite remover o unico administrador existente.
- **Exemplo ou consequencia:** Uma tentativa desse tipo exibe orientacao e mantem o administrador no sistema.

## 4. Requisitos nao funcionais implementados

### RNF-001 - Interface de linha de comando
- **Categoria:** Usabilidade
- **Descricao:** O sistema deve operar por terminal por meio de menus e comandos digitados.
- **Criterio de verificacao:** Todas as interfaces principais e secundarias sao navegadas por entrada textual no terminal.

### RNF-002 - Persistencia local
- **Categoria:** Integridade
- **Descricao:** Os dados devem ser persistidos localmente sem banco externo.
- **Criterio de verificacao:** Alteracoes sao gravadas nos arquivos JSON da pasta `data`.

### RNF-003 - Resposta a entradas invalidas
- **Categoria:** Usabilidade
- **Descricao:** Menus e validadores devem informar opcoes invalidas ou dados incompletos em vez de interromper o uso do sistema.
- **Criterio de verificacao:** Codigos, nomes, valores, quantidades, emails e confirmacoes invalidos exibem mensagens e solicitam novos dados.

### RNF-004 - Restricao de acesso
- **Categoria:** Seguranca
- **Descricao:** O acesso a interfaces administrativas deve ser limitado pelo perfil do usuario.
- **Criterio de verificacao:** Interfaces `admin` apresentam negacao de acesso para usuarios sem esse perfil.

## 5. Limites e funcionalidades nao implementadas

### Compra efetiva
A interface de compra permite localizar um produto pelo nome e solicitar confirmacao, mas nao desconta estoque, nao registra uma venda e nao efetua pagamento. Portanto, ela nao atende a um requisito completo de compra.

### Remocao com auditoria completa
A remocao de produto exclui o registro, mas nao cria um evento de desregistro no historico de produtos.

### Protecoes adicionais
Senhas sao armazenadas em texto simples nos dados locais e nao existe criptografia, integracao externa ou controle de sessao por token.

## 6. Interfaces e integracoes

- **Interface principal:** CLI em Python.
- **Persistencia:** arquivos JSON locais.
- **Integracoes externas:** nenhuma.

## 7. Dependencias e ambiente

- Python 3 com suporte ao operador `match/case`.
- Bibliotecas padrao do Python.
- A pasta `data` deve existir e conter os arquivos JSON utilizados pelo sistema.
- O projeto deve ser iniciado a partir da raiz do repositorio para que os caminhos relativos funcionem corretamente.
