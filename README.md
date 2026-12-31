# 🧹 Dataset Cleaner CLI

[![CI](https://github.com/Neaterry6/dataset-cleaner-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/dataset-cleaner-cli/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

Clean JSONL/CSV datasets for training and evals — dedupe, PII redaction, filtering, train/test split.

Part of the AI & web developer toolkit by [Neaterry6](https://github.com/Neaterry6): [prompt-tester-cli](https://github.com/Neaterry6/prompt-tester-cli) · [llm-cost-calculator](https://github.com/Neaterry6/llm-cost-calculator) · [dataset-cleaner-cli](https://github.com/Neaterry6/dataset-cleaner-cli) · [rag-chunker-toolkit](https://github.com/Neaterry6/rag-chunker-toolkit) · [webhook-tester-cli](https://github.com/Neaterry6/webhook-tester-cli) · [mock-api-server](https://github.com/Neaterry6/mock-api-server) · [env-manager-cli](https://github.com/Neaterry6/env-manager-cli)

## ✨ Features

- **Dedupe** exact rows or by chosen fields
- **PII redaction**: emails, phones, card-like numbers, SSNs, IPs
- **Filters**: drop empty, min/max text length
- **Train/test split** with seed, plus a stats report

## 📦 Install

Requires Python 3.10+. No third-party dependencies.

```bash
pip install git+https://github.com/Neaterry6/dataset-cleaner-cli
```

Or from source:

```bash
git clone https://github.com/Neaterry6/dataset-cleaner-cli
cd dataset-cleaner-cli
pip install -e .
```

## 🚀 Usage

```bash
dataset-cleaner clean data.jsonl -o cleaned.jsonl --redact-pii --min-length 20
dataset-cleaner clean data.csv -o cleaned.csv --dedupe-fields text
dataset-cleaner split cleaned.jsonl --test-ratio 0.2 --seed 42
```

Run `dataset-cleaner --help` for every option. See [`examples/`](examples/) for sample inputs.

## ⚖️ Responsible use

Only use this tool on systems, data and accounts you own or have explicit permission to work with. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
