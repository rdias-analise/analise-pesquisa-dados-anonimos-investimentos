import pandas as pd
import matplotlib.pyplot as plt

dados = {"Idade": ["17 anos"]*19, 
         "Sabe_o_que_e_um_investimento": ["Sim"]*17 + ["Não"]*2,
         "Situacao": (["Trabalho e possuo renda"]*13 +
                      ["Não trabalho"]*1 +
                      ["Mesada"]*4 +
                      ["Outro"]*1
                      ),
         "Atitude": (["Eu já invisto"]*1 +
                     ["Eu nunca investi"]*4 +
                     ["Apenas guardo dinheiro"]*14 +
                     ["Outro"]*0),
         "Divida_propria": ["Sim"]*1 +["Não"]*18,
         "Divida_familiar": ["Sim"]*15 + ["Não"]*4
         }

df = pd.DataFrame(dados)
df.index = df.index + 1
df.to_csv("dados_tabela.csv", index=False)

# quem tem renda investe?
trabalham = df[df["Situacao"] == "Trabalho e possuo renda"]
investem_ou_guardam = trabalham[trabalham["Atitude"].isin(["Eu já invisto", "Apenas guardo dinheiro"])]
print(f"Dos {len(trabalham)} jovens que trabalham, {len(investem_ou_guardam)} conseguem guardar/investir.")

# sabe sobre investimento e pratica?
sabem = df[df["Sabe_o_que_e_um_investimento"] == "Sim"]
praticam = sabem[sabem["Atitude"].isin(["Eu já invisto", "Apenas guardo dinheiro"])]
print(f"Dos {len(sabem)} que sabem o que é um investimento financeiro, apenas {len(praticam)} praticam de alguma forma (investindo ou guardando apenas).")

# influencia familiar ou nao
divida_familia = df[df["Divida_familiar"] == "Sim"]
print(f"Temos {len(divida_familia)} jovens com familiares endividados.")


cruzamento = pd.crosstab(df["Situacao"], df["Atitude"])

cruzamento.plot(kind="bar", stacked=True, figsize=(12,6), colormap="cividis")
plt.title("Relação entre situação financeira atual e atitude com investimentos")
plt.xlabel("Situação dos(as) jovens")
plt.ylabel("Número de jovens")
plt.legend(title="Atitude com o dinheiro")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

print(df)