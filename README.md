<div align="center">

# 🚩 CTF 6 - The Red Flag Protocol

![Interface](ctf6-home.JPG)

### Laboratório educacional de CTF Web · by **Saraiva Digital**

![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

![Categoria](https://img.shields.io/badge/Categoria-Web-red)
![Desafios](https://img.shields.io/badge/Desafios-6-orange)
![Pontos](https://img.shields.io/badge/Pontos-1.100-success)
![Uso](https://img.shields.io/badge/Uso-Educacional-blueviolet)

*Seis desafios sequenciais · pontuação · validação de flags · dicas progressivas*

[🚀 Começar](#-executar) · [🎯 Desafios](#-os-seis-desafios) · [🏆 Pontuação](#-pontuação) · [🛡️ Segurança](#️-observações-de-segurança) · [📄 Licença](#-licença)

</div>

---

> [!NOTE]
> As vulnerabilidades deste laboratório são **intencionais** e utilizam **exclusivamente dados fictícios**.

## 📋 Índice

- [📦 Requisitos](#-requisitos)
- [🚀 Executar](#-executar)
- [🎯 Os seis desafios](#-os-seis-desafios)
- [🔐 Flags esperadas](#-flags-esperadas-gabarito-do-organizador)
- [🏆 Pontuação](#-pontuação)
- [🧪 Testes rápidos](#-testes-rápidos)
- [🛡️ Observações de segurança](#️-observações-de-segurança)
- [📄 Licença](#-licença)

---

## 📦 Requisitos

| | Item | Obrigatório |
|:-:|---|:-:|
| 🐳 | Docker Engine + Docker Compose (ou Docker Desktop) | ✅ |
| 🌐 | Navegador moderno | ✅ |
| 🐉 | Kali Linux com `ffuf` (para o desafio de enumeração) | ➖ Opcional |

---

## 🚀 Instalação

### 1️⃣ Baixe o projeto

```bash
git clone https://github.com/saraivadigital/ctf-6.git

cd ctf-6
```

### 2️⃣ Inicie o container

```bash
docker compose up -d --build
```

### 3️⃣ Acesse o laboratório

Abra no navegador:

```text
http://<IP>:8666
```

| Ação | Comando |
|---|---|
| 📜 Acompanhar logs | `docker compose logs -f` |
| 🛑 Parar | `docker compose down` |
| 🔄 Reconstruir após alterações | `docker compose up -d --build` |

---

## 🎯 Os seis desafios

| # | Desafio | Categoria | Objetivo |
|:-:|---|:-:|---|
| 1️⃣ | **O Início!** | 🔍 Recon | Inspecione o código-fonte HTML e encontre o comentário com a primeira flag. |
| 2️⃣ | **Gateway Oculto** | 📂 Enumeração | Use enumeração de diretórios para encontrar `/hidden-gateway`. |
| 3️⃣ | **Robôs Não Mentem** | 🤖 Recon | Consulte `/robots.txt` e siga o caminho indicado. |
| 4️⃣ | **O Backup Esquecido** | 💾 Exposição | Leia `/backup/old-site.bak` e encontre a anotação sobre a API. |
| 5️⃣ | **Acesso Quebrado** | 🔓 IDOR | Enumere `/api/profile?id=1001` até `1006`. O registro `1006` contém a flag da etapa e a pista da etapa final. |
| 6️⃣ | **A Porta Final** | 👑 JavaScript | Acesse `/final-gate`, inspecione o código-fonte e siga o JS em `/static/js/final-gate.js` para encontrar a flag final. |

```text
 [1] Início ──► [2] Gateway ──► [3] Robots ──► [4] Backup ──► [5] IDOR ──► [6] Porta Final 🏁
```

---

## 🔐 Flags esperadas (gabarito do organizador)

> [!WARNING]
> **Spoiler!** Esta seção é destinada apenas a quem organiza o evento.

<details>
<summary>🙈 Clique para revelar o gabarito</summary>

| # | Flag |
|:-:|---|
| 1 | `CTF6{Primeira_Flag}` |
| 2 | `CTF6{Gateway_Encontrado}` |
| 3 | `CTF6{Robots_Expostos}` |
| 4 | `CTF6{Backup_Recuperado}` |
| 5 | `CTF6{Acesso_Indevido}` |
| 6 | `CTF6{Bom Trabalho!}` |

</details>

---

## 🏆 Pontuação

| Desafio | Pontos | Dificuldade |
|:-:|--:|:-:|
| 1 | 100 | ⭐ |
| 2 | 150 | ⭐⭐ |
| 3 | 150 | ⭐⭐ |
| 4 | 200 | ⭐⭐⭐ |
| 5 | 200 | ⭐⭐⭐ |
| 6 | 300 | ⭐⭐⭐⭐ |
| **🏁 Total** | **1.100** | |

> [!TIP]
> 💡 Cada dica consultada reduz em **50 pontos** a pontuação daquele desafio.
> 💾 O progresso é mantido na **sessão do navegador**.
> 🔄 Use **Reiniciar campanha** para começar novamente.

---

## 🧪 Testes rápidos

```bash
curl http://<IP>:8666/health
curl http://<IP>:8666/robots.txt
curl http://<IP>:8666/api/profile?id=1006
curl http://<IP>:8666/final-gate
curl http://<IP>:8666/static/js/final-gate.js
```

---

## 🛡️ Observações de segurança

> [!CAUTION]
> Este projeto foi feito para **execução local** e **treinamento controlado**.
> **Não publique o serviço diretamente na internet.**

Para uma competição multiusuário real, implemente:

- 🔑 Autenticação
- 🗄️ Armazenamento persistente
- ⏱️ Limitação de tentativas (rate limiting)
- 🛡️ Proteção CSRF
- 📦 Isolamento por jogador/instância

> [!IMPORTANT]
> A flag final está propositalmente no JavaScript público, pois este é o objetivo didático do último desafio.

---

## 📄 Licença

Distribuído sob a **Licença MIT**. Consulte o arquivo [`LICENSE`](LICENSE) para mais detalhes.

> [!NOTE]
> A licença cobre o código do laboratório. As vulnerabilidades são intencionais e destinadas apenas a fins educacionais, então use por sua conta e risco e somente em ambiente controlado.

---

<div align="center">

**🚩 by [Saraiva Digital](#)**

</div>
