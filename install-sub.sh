#!/bin/bash

echo "==============================================="
echo "  Subshift - Instalador Automático (Linux)"
echo "==============================================="

sleep 1

# -----------------------------
# 1. Remover versões antigas do Go
# -----------------------------
echo "[1/7] Removendo versões antigas do Go..."

sudo rm -rf /usr/local/go
rm -rf "$HOME/go"

echo "[OK] Go antigo removido."
sleep 1

# -----------------------------
# 2. Baixar a versão específica do Go
# -----------------------------
GO_VERSION="go1.25.5"
GO_FILE="${GO_VERSION}.linux-amd64.tar.gz"
GO_URL="https://go.dev/dl/${GO_FILE}"

echo "[2/7] Baixando Go ${GO_VERSION}..."
wget -q "$GO_URL" -O "$GO_FILE"

if [[ ! -f "$GO_FILE" ]]; then
    echo "[ERRO] Falha ao baixar Go (${GO_URL})"
    exit 1
fi

echo "✔ Download concluído."

# -----------------------------
# 3. Instalar Go
# -----------------------------
echo "[3/7] Instalando Go..."

sudo tar -C /usr/local -xzf "$GO_FILE"
rm "$GO_FILE"

echo "[OK] Go instalado."

# -----------------------------
# 4. Configurar PATH
# -----------------------------
echo "[4/7] Configurando PATH..."

if ! grep -q "/usr/local/go/bin" "$HOME/.bashrc"; then
    echo 'export PATH=$PATH:/usr/local/go/bin' >> "$HOME/.bashrc"
fi

if ! grep -q "$HOME/go/bin" "$HOME/.bashrc"; then
    echo 'export PATH=$PATH:$HOME/go/bin' >> "$HOME/.bashrc"
fi

export PATH=$PATH:/usr/local/go/bin:$HOME/go/bin

echo "[OK] PATH configurado."

# -----------------------------
# 5. Validar Go
# -----------------------------
echo "[5/7] Validando instalação do Go..."

if ! go version; then
    echo "[ERRO] Go não está funcionando."
    exit 1
fi

sleep 1

# -----------------------------
# 6. Instalar Subfinder e DNSX
# -----------------------------
echo "[6/7] Instalando Subfinder e DNSX..."

go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
go install -v github.com/projectdiscovery/dnsx/cmd/dnsx@latest

# -----------------------------
# 7. Validar ferramentas
# -----------------------------
echo "[7/7] Validando instalações..."

if [[ ! -f "$HOME/go/bin/subfinder" ]]; then
    echo "[ERRO] Subfinder não foi instalado."
    exit 1
fi

if [[ ! -f "$HOME/go/bin/dnsx" ]]; then
    echo "[ERRO] DNSX não foi instalado."
    exit 1
fi

echo ""
echo "==============================================="
echo "  Instalação concluída com sucesso!"
echo "==============================================="
echo "Go: $(go version)"
echo "Subfinder: $($HOME/go/bin/subfinder -version 2>/dev/null)"
echo "DNSX: $($HOME/go/bin/dnsx -version 2>/dev/null)"
echo ""
echo "Execute agora:"
echo "    python3 subshift.py -d dominio.com"
echo "==============================================="
