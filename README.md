# 🏢 Consultor de CNPJs - Python

Script para consultar razão social de empresas a partir de CNPJs usando múltiplas APIs com sistema de fallback.

## 🚀 Funcionalidades
- Consulta CNPJs em lote a partir de arquivo .txt
- Sistema de fallback entre 3 APIs diferentes
- Limpeza e formatação automática de CNPJs
- Exportação para CSV com encoding UTF-8
- Rate limiting configurável

## 🔧 APIs Utilizadas
1. **BrasilAPI** (primária)
2. **ReceitaWS** (fallback 1)
3. **CNPJ.ws** (fallback 2)

## 📦 Instalação
```bash
git clone https://github.com/devjoaomota/consultor-cnpjs.git
cd consultor-cnpjs
pip install -r requirements.txt