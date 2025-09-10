import mplfinance as mpf
import pandas as pd
import os

# Pasta para salvar as imagens dos gráficos
charts_dir = 'imagens_graficos'
if not os.path.exists(charts_dir):
    os.makedirs(charts_dir)

# Tamanho da nossa "janela" em dias (quantos dias cada gráfico vai mostrar)
window_size = 60

# Pasta onde estão os arquivos CSV de dados
data_dir = 'dados_historicos_csv'  # Altere para o caminho correto dos seus arquivos CSV

# Loop através de cada arquivo CSV que baixamos
for csv_file in os.listdir(data_dir):
    if csv_file.endswith('.csv'):
        ticker_name = csv_file.split('.')[0]
        print(f"\nProcessando {ticker_name} para gerar gráficos...")

        file_path = os.path.join(data_dir, csv_file)
        # Read the CSV, skipping the first row, using the second row as header, and setting the first column as the index
        df = pd.read_csv(file_path, skiprows=1, header=0, index_col=0)

        # Explicitly convert the index to datetime, coercing errors
        df.index = pd.to_datetime(df.index, errors='coerce')

        # Drop the first row after setting the index, as it might contain problematic header remnants
        df = df.iloc[1:]

        # Rename columns to standard mplfinance names (assuming order: Close, High, Low, Open, Volume)
        df.columns = ['Close', 'High', 'Low', 'Open', 'Volume']

        # Loop da janela deslizante
        # Vamos do início até o ponto em que ainda caiba uma janela completa
        for i in range(len(df) - window_size):
            # Seleciona o pedaço do dataframe (a janela)
            window_df = df.iloc[i : i + window_size]

            # Define o nome do arquivo da imagem
            # O nome terá o ticker e a data de FIM da janela
            end_date_str = window_df.index[-1].strftime('%Y-%m-%d')
            image_name = f'{ticker_name}_{end_date_str}.png'
            image_path = os.path.join(charts_dir, image_name)

            # Gera e salva o gráfico sem eixos, para a IA focar só no padrão
            mpf.plot(
                window_df,
                type='candle',
                style='charles', # um estilo visual limpo
                axisoff=True,    # remove os eixos x e y
                savefig=dict(fname=image_path, dpi=50, pad_inches=0) # Salva com baixa resolução e sem bordas brancas
            )

        print(f"Gráficos para {ticker_name} gerados com sucesso!")

print("\n\nGeração de todas as imagens concluída!")