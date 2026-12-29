#!/bin/bash

DESTINO="$HOME/farmacia_sus/backups"
DATA=$(date +"%Y-%m-%d_%H-%M")
ARQUIVO="$DESTINO/db_farmacia_sus_$DATA.sql.gz"

# Gera o backup completo (incluindo Triggers, Views e Rotinas) e compacta
mysqldump --triggers --routines --events --single-transaction db_farmacia_sus | gzip > "$ARQUIVO"

# Remove backups com mais de 30 dias
find "$DESTINO" -name "db_farmacia_sus_*.sql.gz" -type f -mtime +30 -delete
