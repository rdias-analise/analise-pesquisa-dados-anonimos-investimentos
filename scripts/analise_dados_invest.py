import pandas as pd
import matplotlib.pyplot as plt

tabela = pd.read_csv("dados_jovens_invest.csv")
tabela.to_csv("tabela_de_invest_final _arrumada.csv")
tabela.index = tabela.index + 1
tabela = tabela.dropna(how="all")
tabela = tabela.dropna()


print(tabela.to_string())


# situacao financeira x atitude
cruzamento1 = pd.crosstab(tabela["Situação"], tabela["Atitude"])
ax1 = cruzamento1.plot(kind="barh", stacked=True, figsize=(11,6), colormap="Set2")
#plt.title("Relação entre a situação financeira e a atitude com investimentos", fontsize=14)
plt.xlabel("Número de jovens", fontsize=12)
plt.ylabel("Situação dos(as) jovens", fontsize=12)
plt.xticks(rotation=0)
plt.legend(title="Atitude com o dinheiro", bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.savefig("grafico_1_situacao_atitude.png", dpi=300)
plt.show()
plt.close()

# familia endividade x atitude do jovem
cruzamento2 = pd.crosstab(tabela["Dívida familiar"], tabela["Atitude"])
ax2 = cruzamento2.plot(kind="bar", stacked=True, figsize=(10,6), colormap="Set2")
#plt.title("Influência do endividamento familiar na atitude financeira do(a) jovem", fontsize=14)
plt.xlabel("A família do(a) jovem possui dívida(s)?", fontsize=12)
plt.ylabel("Número de jovens", fontsize=12)
plt.xticks(rotation=0)
plt.legend(title="Atitude do jovem", bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.savefig("grafico_2_familia_atitude.png", dpi=300)
plt.show()
plt.close()

# situacao do jovem x familia endividada
cruzamento3 = pd.crosstab(tabela["Situação"], tabela["Dívida familiar"])
ax3 = cruzamento3.plot(kind="bar", stacked=True, figsize=(12,6), colormap="Set3")
#plt.title("Distribuição do endividamento familiar por situação do(a) jovem", fontsize=14)
plt.xlabel("Situação dos(as) jovens", fontsize=12)
plt.ylabel("Número de jovens", fontsize=12)
plt.xticks(rotation=0)
plt.legend(title="Família possui dívida?", bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.savefig("grafico_3_situacao_familia.png", dpi=300)
plt.show()
plt.close()

# sabe o que é um investimento x familia endividada
cruzamento4 = pd.crosstab(tabela["Sabe o que é um investimento"], tabela["Dívida familiar"])
ax4 = cruzamento4.plot(kind="bar", stacked=True, figsize=(12,6), colormap="Set3")
#plt.title("Conhecimento do jovem sobre o que é um investimento e sua relação com a dívida familiar", fontsize=14)
plt.xlabel("O(a) jovem sabe o que é um investimento financeiro?", fontsize=12)
plt.ylabel("Número de jovens", fontsize=12)
plt.xticks(rotation=0)
plt.legend(title="Família possui dívida?", bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.savefig("grafico_4_conhecimento_familia.png", dpi=300)
plt.show()
plt.close()

print("Todos os gráficos foram gerados e salvos")
print(f"Total dos alunos lidos {len(tabela)}")




















