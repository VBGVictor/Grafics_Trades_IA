import yfinance as yf
import pandas as pd
import os

# Pasta para salvar os dados
data_dir = 'dados_historicos_csv'
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

# Substitua esta lista pelos tickers que você deseja baixar
tickers = ['VALE3.SA', 'PETR4.SA', 'ITUB4.SA', 'MGLU3.SA', 'USIM5.SA', 'BPAC11.SA', 'EMBR3.SA', 'BEEF3.SA']

# Loop para baixar e salvar os dados de cada ticker
for ticker in tickers:
    try:
        print(f"Baixando dados para {ticker}...")
        # Baixa os dados
        data = yf.download(ticker, start='2021-01-01', end='2025-09-08')

        # Verifica se retornou dados
        if data.empty:
            print(f"Não foram encontrados dados para {ticker}. Pulando.")
            continue

        # Salva em um arquivo CSV
        file_path = os.path.join(data_dir, f'{ticker}.csv')
        data.to_csv(file_path)
        print(f"Dados de {ticker} salvos em {file_path}")

    except Exception as e:
        print(f"Ocorreu um erro ao baixar dados para {ticker}: {e}")

print("\nDownload de todos os dados históricos concluído!")