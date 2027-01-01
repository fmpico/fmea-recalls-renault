# FMEA de recalls Renault

Que controle teria barrado cada carro antes de ele sair da fábrica? Este projeto aplica o FMEA de processo a oito falhas reais de fabricação que viraram recall da Renault no Brasil.

**[Abrir o app](https://fmpico.github.io/fmea-recalls-renault/)**

## O que os recalls mostram

Do primeiro carro afetado até a convocação dos donos, passaram de 122 a 1.154 dias. A mediana foi de 327 dias.

![Dias entre o primeiro carro afetado e a convocação, em oito recalls](imagens/prazos.png)

## O que o app faz

- Abre cada caso com função, modo de falha, efeito, causa divulgada e fontes.
- Recalcula a prioridade quando você muda severidade, ocorrência ou detecção.
- Registra a ação, com responsável, prazo e situação, e mostra o risco antes e depois.
- Aceita falhas novas e copia a tabela para o Excel.

As alterações ficam salvas só no navegador de quem usa.

![Um caso aberto no app, com notas, prioridade e ação](imagens/app.png)

## O que é real e o que é estimado

| Informação | Origem |
|---|---|
| Modelo, datas, defeito, risco e quantidade | Avisos de recall, documentos do Ministério da Justiça e imprensa |
| Severidade | Risco descrito no recall: 10 sem aviso ao motorista, 9 com sinal perceptível |
| Ocorrência | Estimada pelo tempo de produção afetada |
| Detecção, controle da época e ações | Estimativa do autor |

A Renault não publica seus FMEAs nem seus controles de processo.

## Método

- **NPR** = severidade × ocorrência × detecção, cada uma de 1 a 10.
- **Ocorrência:** 3 para até 2 semanas de produção afetada, 5 para até 3 meses, 6 para até 1 ano e 7 acima disso.
- **Prioridade:** a severidade pesa mais que o NPR. Com severidade 9 ou 10, a prioridade é alta se a ocorrência for 4 ou mais, ou a detecção 7 ou mais. É uma regra própria e simplificada, não a tabela oficial AIAG-VDA.

## Limitações

- Carro convocado não é carro com defeito: muitos só passam por verificação.
- Só entraram recalls ligados à fabricação de uma peça ou do carro. A lista não é completa.
- A quantidade de carros não foi confirmada em dois casos: rodas do Kardian e roscas do Duster.
- No recall das roscas do Duster, as fontes divergem entre 16/05 e 05/06/2025. O cálculo usa a primeira data.
- As notas depois da ação são metas, não resultados medidos.

## Como atualizar os casos

Os dados ficam em `casos.json`, com as fontes de cada recall. Depois de editar, rode `python montar.py` para gerar o `index.html`. Não é preciso instalar nada além do Python.

## Os três projetos

1. [Matriz de risco](https://github.com/fmpico/matriz-risco-renault-dacia): onde os carros falham na rua.
2. **FMEA de recalls**: como a fábrica poderia evitar.
3. [Segurança funcional](https://github.com/fmpico/seguranca-funcional-direcao): como o sistema deve se proteger.

Projeto independente de portfólio, sem vínculo com a Renault.
