# Selenium Login Tests (pytest)

Este projeto contém testes automatizados em **Python + Selenium + pytest** para os casos de teste de login descritos no arquivo da atividade.

## Pré‑requisitos
- Python 3.10+
- Google Chrome instalado
- (Opcional) Ambiente virtual (venv)

## Instalação
```bash
pip install -r requirements.txt
```

## Execução
```bash
pytest -q
```
Gera screenshots em `./artifacts/` quando um teste falha.

## Estrutura
```
testes_automatizados_logins/
  ├─ requirements.txt
  ├─ README.md
  ├─ conftest.py
  ├─ utils.py
  └─ tests/
      └─ test_logins.py
```

## Observações
- Os testes usam **webdriver-manager** para baixar o ChromeDriver compatível automaticamente.
- Todos os testes são de **login válido**, conforme os casos presentes no documento enviado.
- Mensagens/URLs de sucesso são validadas com **esperas explícitas** (WebDriverWait).
