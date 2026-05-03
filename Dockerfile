FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# 系统依赖 + 完整 LaTeX（论文翻译/校对需要）
RUN apt-get update && apt-get install -y --no-install-recommends \
    git wget curl build-essential \
    texlive-full \
    pdf2svg \
    libgl1-mesa-glx libglib2.0-0 \
    ffmpeg \
    fonts-noto-cjk fonts-noto \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN chmod +x start.sh

EXPOSE 8080

CMD ["bash", "start.sh"]
