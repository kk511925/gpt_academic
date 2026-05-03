#!/bin/bash
set -e

echo "=========================================="
echo "  GPT Academic - Fetching Models..."
echo "=========================================="

# 自动获取中转 API 的可用模型
MODELS=$(python3 fetch_models.py 2>/dev/null)
if [ -n "$MODELS" ] && [ "$MODELS" != "[]" ]; then
    export AVAIL_LLM_MODELS="$MODELS"
    echo "Available models: $MODELS"
else
    export AVAIL_LLM_MODELS='["gpt-4o","gpt-4o-mini","gpt-3.5-turbo"]'
    echo "Using fallback models"
fi

echo "=========================================="
echo "  Starting GPT Academic..."
echo "=========================================="

exec python3 main.py
