# TLM — Personal AI Assistant

![Status](https://img.shields.io/badge/status-early%20development-orange) ![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green)

TLM is a student-led project exploring a modular, privacy-conscious personal AI assistant. Its goal is to make local and cloud AI integrations, memory, voice and everyday automation easier to understand, extend and control.

## Project status

This repository is an initial public scaffold. It contains a small, runnable diagnostic CLI and tests. The broader assistant capabilities described below are planned, not implemented in this scaffold. It does not claim existing users, downloads or external contributions.

## Quick start

Requires Python 3.11 or newer. From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e .
python -m tlm --diagnostics
python -m unittest discover -s tests -v
```

The diagnostic command reports only Python version, operating system and supported language codes. It does not make network requests or read personal files.

## Roadmap

- [x] Initial package, diagnostics and unit tests
- [ ] Model-provider interfaces and optional local model support
- [ ] User-controlled memory with export and deletion
- [ ] Planning and multi-agent orchestration
- [ ] Voice interface and accessibility in Portuguese and English
- [ ] Permission-based actions and automation
- [ ] Security review and user documentation

See [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md) and [contribution guide](CONTRIBUTING.md).

## Privacy and security

No API keys are needed for the initial scaffold. Never commit credentials, private conversations, personal data or model-provider tokens. See [SECURITY.md](SECURITY.md).

## Contributing

Bug reports, documentation improvements and small, focused pull requests are welcome. This is a learning project and contributions should be constructive and transparent.

## License

MIT. See [LICENSE](LICENSE).
