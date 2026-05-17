from pulp import *

model = LpProblem("Probleme_Sac_A_Dos", LpMaximize)

x1 = LpVariable("Objet_1", cat="Binary")
x2 = LpVariable("Objet_2", cat="Binary")
x3 = LpVariable("Objet_3", cat="Binary")

model += 3*x1 + 4*x2 + 5*x3
model += 2*x1 + 3*x2 + 4*x3 <= 5

model.solve()

print("Statut :", LpStatus[model.status])
print("Objet 1 =", value(x1))
print("Objet 2 =", value(x2))
print("Objet 3 =", value(x3))
print("Valeur Maximale =", value(model.objective))