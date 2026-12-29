# Guia de manutenção e qualidade

## Responsabilidades e arquitetura

`pages/` concentra Page Objects; `data/` fornece massa de teste; `support/` contém evidências e conversão monetária; `tests/` valida fluxos e helpers. O componente de produto é compartilhado entre catálogo e carrinho.

## Verificação antes de enviar alterações

Execute na raiz do projeto, em um ambiente isolado. Consulte o README para a instalação e a suíte completa.

```bash
python -m pip install -r requirements.txt
python -m pytest -q tests/test_money_unit.py tests/test_checkout_unit.py
```

A execução rápida não substitui os testes de integração/E2E definidos nos workflows. Confira o resultado e os artefatos da revisão no GitHub Actions.

## Riscos específicos

Compare valores monetários com `Decimal`. Use credenciais fictícias fornecidas pelo ambiente de demonstração. O E2E depende do SauceDemo externo e não deve confundir indisponibilidade do site com defeito do framework.

## Checklist de revisão

- [ ] Nomes claros e funções com uma responsabilidade; preservar contratos públicos e a arquitetura existente.
- [ ] Cobrir o comportamento alterado com testes determinísticos, incluindo caso negativo ou de fronteira quando aplicável.
- [ ] Evitar código duplicado, dependências desnecessárias e dados sensíveis em código, logs ou relatórios.
- [ ] Atualizar configuração/documentação quando a execução mudar; preservar evidências históricas.
- [ ] Revisar o diff e verificar todos os checks aplicáveis antes do merge. Não tratar validação parcial como aprovação da suíte completa.
