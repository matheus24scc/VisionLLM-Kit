# VisionLLM-Kit

CLI zero-dep que gerencia um dataset de pares (imagem, prompt) para LLMs de visao: add, validate, export JSONL.

## Install
```
pip install .
```
## Uso
```
VisionLLM-Kit dataset.json add foto.jpg "descreva a cena"
VisionLLM-Kit dataset.json validate --root ./imagens
VisionLLM-Kit dataset.json export out.jsonl
```
