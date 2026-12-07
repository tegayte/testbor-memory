#!/usr/bin/env bash
# Копирует рабочие правила TestBor из папки проекта в этот репозиторий.
# Использование: ./sync.sh [папка-источник]  (по умолчанию /mnt/project-files/testbor/)
set -euo pipefail
SRC="${1:-/mnt/project-files/testbor/}"
DST="$(cd "$(dirname "$0")" && pwd)"
cd "$DST"
# Убрать старые копии (кроме служебных файлов репозитория), чтобы удаленные в проекте файлы удалялись и здесь
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name README.md ! -name sync.sh ! -name .gitignore -exec rm -rf {} +
# Скопировать все, кроме README источника
( cd "$SRC" && tar cf - --exclude=./README.md --exclude=./uploads --exclude=./memory/account \
    --exclude=./memory/project-testbor/areas/claude-subscription.md . ) | tar xf - --no-same-owner --no-overwrite-dir
