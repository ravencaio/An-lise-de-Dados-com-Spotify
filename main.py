import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme("notebook")

df = pd.read_csv("spotify_data clean.csv")

top_artistas = df['artist_name'].value_counts().head(10)

# O primeiro gráfico mostrará os artistas com mais músicas no Ranking do Spotify.

plt.figure(figsize=(10,6))
sns.barplot(x= top_artistas.values, y= top_artistas.index, palette="mako")

plt.title('Top 10 Artistas com Mais Músicas no Ranking', fontsize=14)
plt.xlabel('Quantidade de Músicas')
plt.ylabel('Artista')

plt.show()

# Outro gráfico mostrando agora um histograma da distribuição da duração das músicas.

plt.figure(figsize=(8, 5))
sns.histplot(df['track_duration_min'], bins=20, kde=True, color='purple')

plt.title('Distribuição da Duração das músicas')
plt.xlabel('Duração (em minutos)')
plt.ylabel('Frequência (Nº de Músicas)')
plt.show()

# Agora, um gráfico mostrando a relação entre os seguidores de um artista e a popularidade dele.
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='artist_followers', y='artist_popularity', alpha=0.7)

plt.title('Relação entre Seguidores e Popularidade')
plt.xlabel('Seguidores')
plt.ylabel('Popularidade')
plt.show()
