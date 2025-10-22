import pandas as pd
import matplotlib.pyplot as plt

# Dados simulados
dados = {
    "Usuários": [10, 100, 1000],
    "1 Instância": [1.5, 5.8, 14.2],
    "2 Instâncias": [1.2, 4.3, 10.5],
    "3 Instâncias": [1.0, 3.5, 8.9],
}

df = pd.DataFrame(dados)

plt.figure(figsize=(8,5))
plt.bar(df["Usuários"] - 20, df["1 Instância"], width=20, label="1 instância")
plt.bar(df["Usuários"], df["2 Instâncias"], width=20, label="2 instâncias")
plt.bar(df["Usuários"] + 20, df["3 Instâncias"], width=20, label="3 instâncias")

plt.title("Tempo médio de resposta x Número de usuários")
plt.xlabel("Número de usuários")
plt.ylabel("Tempo de resposta (s)")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("grafico_tempo_resposta.png")
