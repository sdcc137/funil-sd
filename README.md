# Funil SD Leggions 🟣

Funil de atendimento e qualificação em português: **fluxo em JSON → chatbot qualifica → humano fecha**. Feito para serviços reais (site para empresa, bot WhatsApp/Telegram, camisa personalizada, divulgação/parceria), só para quem chamou primeiro ou deu opt-in.

Fora deste pacote, de propósito: disparo em massa, spam, lista raspada, comentar palavra-chave em post alheio, promessa de ganho e pagamento dentro do fluxo. Isso não entra.

## O que tem

| Arquivo | Para que serve |
|---|---|
| `fluxo-sd.json` | Fluxo completo em grafo genérico: boas-vindas, menu, coleta enxuta, consentimento, resumo, handoff humano e objeções |
| `simulador.py` | Roda o fluxo no terminal para testar a conversa inteira, sem conta em serviço nenhum |
| `teste-simulador.txt` | Transcrição de uma conversa de exemplo já testada |

## Instalação e uso

Só precisa de Python 3:

```bash
git clone https://github.com/sdcc137/funil-sd.git
cd funil-sd
python3 simulador.py --demo   # conversa de exemplo automática
python3 simulador.py          # você responde como se fosse o cliente
```

Nas perguntas de menu, responda com o número da opção.

## Como o fluxo funciona

1. **Boas-vindas** explicando o serviço, sem compromisso.
2. **Menu de serviços:** site / bot / camisa / divulgação / só tirar dúvida.
3. Para site: **Sim/Não — quer ver uma prévia antes de decidir?** Sem preço fechado no automático; prévia e orçamento são sob consulta.
4. **Coleta enxuta:** nome, negócio, cidade, site/Instagram opcional, objetivo, urgência e canal de retorno.
5. **Consentimento:** o resumo só vai para atendimento humano se a pessoa disser sim. Se disser não, encerra sem repassar dados.
6. **Resumo + handoff:** o robô entrega organizado; quem vende e negocia é gente.
7. **Objeções** respondidas sem promessa de resultado.

## Regras de uso

- Só para quem **chamou primeiro ou deu opt-in**.
- Sem preço fechado no automático e sem promessa de venda/renda/prazo.
- Sem pedir senha, código ou chave de ninguém.
- Coletar só o necessário, dizer para que serve e respeitar o "não" e o "para" na hora.

> Nota honesta: `fluxo-sd.json` é um blueprint executável no simulador, não um arquivo comprovadamente importável direto no Typebot (o schema interno muda entre versões). Para converter, exporte um fluxo real da sua conta e converta preservando textos e ramificações, testando em rascunho antes de publicar.

## Licença

[MIT](LICENSE) © Emanuel (SD Leggions)
