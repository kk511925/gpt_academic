#!/usr/bin/env python3
import requests
import json
import os
import sys

def fetch_models():
    api_key = os.environ.get('API_KEY', '')
    api_base = 'https://11api.zeabur.app/v1'

    try:
        resp = requests.get(
            f'{api_base}/models',
            headers={'Authorization': f'Bearer {api_key}'},
            timeout=15
        )
        resp.raise_for_status()
        data = resp.json().get('data', [])

        models = []
        # 这些关键词的模型不是聊天模型，跳过
        skip_keywords = [
            'embedding', 'moderation', 'davinci', 'babbage',
            'whisper', 'tts', 'dall-e', 'text-search',
            'text-similarity', 'code-search'
        ]
        # 这些前缀是 gpt_academic 原生支持的 OpenAI 模型
        native_prefixes = ('gpt-', 'o1-', 'o3-', 'o4-', 'chatgpt-')

        for m in data:
            mid = m.get('id', '')
            if not mid:
                continue
            # 跳过非聊天模型
            if any(kw in mid.lower() for kw in skip_keywords):
                continue
            # OpenAI 原生模型直接用
            if any(mid.startswith(p) for p in native_prefixes):
                models.append(mid)
            else:
                # 其他模型加 one-api- 前缀，走 OpenAI 兼容接口
                models.append(f'one-api-{mid}')

        models = sorted(list(set(models)))
        if models:
            return models

    except Exception as e:
        print(f'[fetch_models] Error: {e}', file=sys.stderr)

    # 获取失败时的兜底模型
    return ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo"]

if __name__ == '__main__':
    models = fetch_models()
    print(json.dumps(models))
