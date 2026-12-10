# CTF 6 — The Red Flag Protocol · by Saraiva Digital

Laboratório educacional de CTF Web com seis desafios sequenciais, pontuação, validação de flags e dicas progressivas. As vulnerabilidades são intencionais e utilizam exclusivamente dados fictícios.

## Requisitos
- Docker Engine + Docker Compose (ou Docker Desktop)
- Navegador moderno
- Opcional: Kali Linux com `ffuf` para o desafio de enumeração

## Executar

```bash
docker compose up -d --build
```

Acesse `http://localhost:8080`.

Para acompanhar os logs: `docker compose logs -f`
Para parar: `docker compose down`
Para reconstruir após alterações: `docker compose up -d --build`

## Os seis desafios

1. **O Início!** — inspecione o código-fonte HTML e encontre o comentário com a primeira flag.
2. **Gateway Oculto** — use enumeração de diretórios para encontrar `/hidden-gateway`.
3. **Robôs Não Mentem** — consulte `/robots.txt` e siga o caminho indicado.
4. **O Backup Esquecido** — leia `/backup/old-site.bak` e encontre a anotação sobre a API.
5. **Acesso Quebrado** — enumere `/api/profile?id=1001` até `1006`. O registro `1006` contém a flag da etapa e a pista da etapa final.
6. **A Porta Final** — acesse `/final-gate`, inspecione o código-fonte e siga o JavaScript carregado em `/static/js/final-gate.js` para encontrar a flag final.

## Flags esperadas (gabarito do organizador)

- `CTF6{Primeira_Flag}`
- `CTF6{Gateway_Encontrado}`
- `CTF6{Robots_Expostos}`
- `CTF6{Backup_Recuperado}`
- `CTF6{Acesso_Indevido}`
- `CTF6{Bom Trabalho!}`

## Pontuação

| Desafio | Pontos |
|---|---:|
| 1 | 100 |
| 2 | 150 |
| 3 | 150 |
| 4 | 200 |
| 5 | 200 |
| 6 | 300 |
| **Total** | **1.100** |

Cada dica consultada reduz em 50 pontos a pontuação daquele desafio. O progresso é mantido na sessão do navegador. Use **Reiniciar campanha** para começar novamente.

## Testes rápidos

```bash
curl http://localhost:8080/health
curl http://localhost:8080/robots.txt
curl 'http://localhost:8080/api/profile?id=1006'
curl http://localhost:8080/final-gate
curl http://localhost:8080/static/js/final-gate.js
```

## Observações de segurança

Este projeto foi feito para execução local e treinamento controlado. Não publique o serviço diretamente na internet. Para uma competição multiusuário real, implemente autenticação, armazenamento persistente, limitação de tentativas, proteção CSRF e isolamento por jogador/instância. A flag final está propositalmente no JavaScript público, pois este é o objetivo didático do último desafio.
