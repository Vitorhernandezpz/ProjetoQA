# Exercício 1.1 · Limite de unidades por pedido

## Nova regra de negócio

Cada pedido pode conter no máximo **10 unidades**, inclusive quando há estoque suficiente para uma compra maior. Esse limite fixo é uma decisão didática deste laboratório.

A função `remaining_stock` já implementa a regra. Sua tarefa é escrever os testes unitários e avaliar se detectam violações do requisito.

O estoque de entrada continua sendo um inteiro não negativo e a quantidade solicitada continua sendo inteira.

## Requisito para a issue

Título sugerido — **Verificar o limite de dez unidades por pedido**.

Como responsável pela loja, quero limitar cada pedido a dez unidades. Pedidos acima do limite devem ser recusados com `ValueError` e a mensagem `Order limit exceeded`.

As validações seguem esta prioridade quando mais de uma condição impede a compra.

1. Quantidade zero ou negativa gera `Quantity must be positive`.
2. Quantidade acima de dez gera `Order limit exceeded`.
3. Quantidade maior que o estoque gera `Insufficient stock`.
4. Uma compra válida retorna o estoque menos a quantidade solicitada.

| Estoque | Quantidade | Resultado esperado | Motivo do exemplo |
| --- | --- | --- | --- |
| 20 | 10 | Saldo 10 | Exatamente no limite, compra aceita |
| 20 | 11 | `ValueError`, `Order limit exceeded` | Imediatamente acima, com estoque suficiente |
| 5 | 11 | `ValueError`, `Order limit exceeded` | Duas restrições violadas, prevalece o limite do pedido |

O caso `(20, 11)` acrescenta informação à suíte. Antes, uma quantidade positiva menor que o estoque era aceita. Agora há uma fronteira em dez unidades, independente do estoque disponível.

Os três exemplos acima definem o escopo desta prática. O caso `(5, 11)` verifica a prioridade entre as recusas. Se a validação de estoque vier primeiro, ele receberá `Insufficient stock`, contrariando o requisito. Já `(20, 11)` continua recebendo a mensagem correta mesmo com essa inversão.

```gherkin
# language: pt
Funcionalidade: Limite de unidades por pedido
  Cenário: Comprar exatamente o limite permitido
    Dado que há 20 unidades disponíveis
    Quando solicito 10 unidades
    Então o saldo resultante é 10

  Cenário: Exceder o limite com estoque suficiente
    Dado que há 20 unidades disponíveis
    Quando solicito 11 unidades
    Então a compra é recusada por exceder o limite do pedido

  Cenário: Exceder o limite e o estoque simultaneamente
    Dado que há 5 unidades disponíveis
    Quando solicito 11 unidades
    Então a compra é recusada por exceder o limite do pedido
```

## Critérios de aceite dos testes

- [ ] O caso `(20, 10)` verifica saldo 10.
- [ ] O caso `(20, 11)` verifica `ValueError` com `Order limit exceeded`.
- [ ] O novo caso `(5, 11)` verifica `ValueError` com `Order limit exceeded`, confirmando a prioridade da recusa.
- [ ] Casos válidos comparam o saldo retornado com o esperado.
- [ ] Casos recusados verificam o tipo da exceção e a mensagem correspondente.
- [ ] Os IDs descrevem a intenção dos casos parametrizados.
- [ ] A suíte existente continua passando.
- [ ] Cada defeito do exercício abaixo causa ao menos uma falha nos novos testes.

## Escreva e execute

Em `tests/unit/test_inventory.py`, complete os testes que você já escreveu.

1. Mantenha o caso `(20, 10)` em `test_purchase_buy_limit_unit`.
2. Acrescente `(5, 11)` à lista de parâmetros de `test_purchase_order_limit_exceeded`, junto de `(20, 11)`. Os dois casos compartilham a verificação de `ValueError` com a mensagem `Order limit exceeded`.
3. Adicione IDs descritivos, como `order-limit-with-enough-stock` e `order-limit-takes-priority`, na mesma ordem dos parâmetros. Para a compra válida, pode usar `buy-at-order-limit`.

Essa ampliação adiciona uma execução à suíte. Com os dez casos da última revisão, o total passa a onze.

Execute a suíte a partir da raiz do projeto.

```powershell
.\.venv\Scripts\python.exe -m pytest -v tests/unit
```

Registre o total de casos e os status exibidos. Na compra válida, a função retorna saldo 10 e o teste deve apresentar `PASSED`. Na recusa esperada, a função lança a exceção e o teste também deve apresentar `PASSED`, pois verificou o comportamento exigido.

## Investigue a capacidade de detectar defeitos

Faça uma alteração temporária por vez em `inventory.py`, mantendo as expectativas dos testes. Antes de executar, preveja quais casos falharão. Restaure a regra correta após cada experimento.

1. Troque `quantity > 10` por `quantity >= 10`.
2. Troque o limite `10` por `11`.
3. Mova a verificação do limite para depois da verificação de estoque insuficiente.

| Alteração temporária | Caso que deve detectar o defeito | Requisito violado |
| --- | --- | --- |
| Usar `quantity >= 10` | `(20, 10)` | Comprar exatamente dez unidades deve ser permitido |
| Aumentar o limite para 11 | `(20, 11)` | Comprar onze unidades deve ser recusado mesmo com estoque suficiente |
| Validar estoque antes do limite | `(5, 11)` | A recusa por limite deve prevalecer quando as duas restrições são violadas |

Registre, para cada experimento, o caso que revelou a falha e qual requisito foi violado. Após restaurar a implementação, rode a suíte completa.

## Entrega no GitHub

Abra uma issue com a regra e os critérios deste guia. Crie uma branch a partir da `main` e apresente a implementação da nova regra, o guia e seus testes no PR. Associe a issue com `Closes #N`, substituindo `N` pelo número real.

Revise o diff para confirmar que os defeitos temporários foram restaurados. Registre as evidências dos experimentos no PR e confira a CI antes de integrar.
