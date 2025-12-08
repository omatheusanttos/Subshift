<img width="1024" height="270" alt="image" src="https://github.com/user-attachments/assets/24650d68-dfb6-405d-b12a-a0dfbf080ed2" />

# 🔍 Subshift – Subdomain & DNS Recon Pipeline  
**Ferramenta de Reconhecimento Automatizado usando Subfinder + DNSX**

`Subshift` é uma ferramenta desenvolvida para ajudar profissionais de segurança, analistas de redes, equipes de infraestrutura e pesquisadores que precisam consultar subdomínios, resolver registros DNS e manter um histórico organizado das descobertas.  

O objetivo principal é **criar um pipeline simples, estável e altamente organizado** para gerar arquivos `.txt` limpos e estruturados, facilitando análises posteriores, correlações e diffs ao longo do tempo.

---

## 🚀 Instalação

### 🐧 Instalação no Linux
```bash
sudo apt update
sudo apt install golang python3 -y

go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
go install github.com/projectdiscovery/dnsx/cmd/dnsx@latest

echo 'export PATH="$PATH:$HOME/go/bin"' >> ~/.bashrc
source ~/.bashrc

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
### 🧪 Como Usar

#### Execução simples:
```bash
python3 subshift.py -d dominio.com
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

## 📂 Estrutura de Pastas

```
Resultados/
└── dominio.com/
    ├── subdominios_dominio.com.txt
    ├── ips_dominio.com.txt
    ├── cnames_dominio.com.txt
    ├── relacao_dominio.com.txt
```

## 📊 Exemplo de Output

```
[!] Subdomínios: 5 novos, 0 removidos
[!] IPs Únicos: 3 novos, 1 removido
[+] CNAMEs: Nenhuma mudança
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

