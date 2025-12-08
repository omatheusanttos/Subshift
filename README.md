<img width="1024" height="270" alt="image" src="https://github.com/user-attachments/assets/244fc2b8-0756-4448-9176-379107a0b5de" />

# 🔍 Subshift – Subdomain & DNS Recon Pipeline  
**Ferramenta de Reconhecimento Automatizado usando Subfinder + DNSX**

`Subshift` é uma ferramenta desenvolvida para ajudar profissionais de segurança, analistas de redes, equipes de infraestrutura e pesquisadores que precisam consultar subdomínios, resolver registros DNS e manter um histórico organizado das descobertas.  

O objetivo principal é **criar um pipeline simples, estável e altamente organizado** para gerar arquivos `.txt` limpos e estruturados, facilitando análises posteriores, correlações e diffs ao longo do tempo.

---

## 🚀 Instalação

### 🐧 Instalação no Linux (instalador)
```bash
git clone https://github.com/omatheusanttos/Subshift.git
cd Subshift

chmod +x install_subshift.sh
./install_subshift.sh

# Verificar instalação
go version
$HOME/go/bin/subfinder -version
$HOME/go/bin/dnsx -version
```


### 🪟 Instalação no Windows
```bash
winget install -e --id GoLang.Go
go version -> Verifique a instalação do GO

go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
go install github.com/projectdiscovery/dnsx/cmd/dnsx@latest

Caso o PATH não esteja configurado -> setx PATH "%PATH%;%USERPROFILE%\go\bin"

```
---
## 🧪 Como Usar

#### Execução simples:

```bash
python3 subshift.py -d hackerone.com

           _         _     _  __ _
          | |       | |   (_)/ _| |
 ___ _   _| |__  ___| |__  _| |_| |_
/ __| | | | '_ \/ __| '_ \| |  _| __|
\__ \ |_| | |_) \__ \ | | | | | | |_
|___/\__,_|_.__/|___/_| |_|_|_|  \__|

[RUN] Iniciando scan em: hackerone.com (Aguarde...)
[DEBUG] Executando pipeline...
[FIM] Tempo: 14.97s | Resultados brutos: 24

==================================================
 RELATÓRIO DE MUDANÇAS: hackerone.com
==================================================
  [!] Subdomínios: 24 novos, 0 removidos.

    [+] Novos Subdomínios (24):
      + 3d.hackerone.com
      + a.ns.hackerone.com
      + api.hackerone.com
      + apis.hackerone.com
      + b.ns.hackerone.com
      + design.hackerone.com
      + docs.hackerone.com
      + email.hackerone.com
      + events.hackerone.com
      + go.hackerone.com
      + gslink.hackerone.com
      + info.hackerone.com
      + links.hackerone.com
      + mta-sts.forwarding.hackerone.com
      + mta-sts.hackerone.com
      + mta-sts.managed.hackerone.com
      + ns.hackerone.com
      + o1.email.hackerone.com
      + o2.email.hackerone.com
      + o3.email.hackerone.com
      ... e mais 4
```
## 📂 Estrutura de Pastas

```
Resultados/
└── hackerone.com/
    ├── subdominios_dominio.com.txt
    ├── ips_dominio.com.txt
    ├── cnames_dominio.com.txt
    ├── relacao_dominio.com.txt
```


## ✨ Resumo do que a ferramenta faz
✔ Descoberta de subdomínios\
✔ Resolução DNS completa  
✔ Geração de resultados em **arquivos .txt organizados por domínio**  
✔ Comparação automática com resultados anteriores (**baseline**)  
✔ Detecção de mudanças: novos hosts, novos IPs, novos CNAMEs    
✔ Saída limpa, organizada e ideal para análises, reports e auditorias  

---
 

## 🧠 Como o Pipeline Funciona
Fluxo completo:

```
[Subfinder] → lista de subdomínios  
     │  
     ▼  
[DNSX] → resolução DNS  
     │  
     ▼  
[Python] → organização e comparação  
     │  
     ├── subdominios.txt  
     ├── ips.txt  
     ├── cnames.txt  
     ├── relacao.txt  
     ▼  
[Baseline] → comparação automática
```

---


## 📌 Mudanças Futuras  
- [ ] CSV export  
- [ ] Relatório HTML  
- [ ] Dashboard em Flask  
- [ ] Execução paralela  

---

## 🤝 Créditos
- Subfinder — https://github.com/projectdiscovery  
- DNSX — https://github.com/projectdiscovery
- Python 3  
- Desenvolvido por: **omatheusanttos**  

