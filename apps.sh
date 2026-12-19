#!/bin/bash
# Copia o Meu Editor e o Revelar (repositórios próprios) para dentro do painel, onde os clientes usam.
# Rode depois de publicar uma mudança em ~/Editor ou ~/Revelar; em seguida, commit e push daqui.
set -e
cd "$(dirname "$0")"
copiar() {   # origem, destino: só o que está commitado, sem o que é do servidor ou de venda
  rm -rf "painel/$2"; mkdir -p "painel/$2"
  git -C "$1" archive HEAD | tar -x -C "painel/$2" --exclude='supabase*' --exclude='docs*' --exclude='vendas.html' --exclude='*.md' --exclude='.*' --exclude='CNAME'
}
copiar ~/Editor editor
copiar ~/Revelar revelar
du -sh painel/editor painel/revelar
