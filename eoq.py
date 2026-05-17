from pulp import *
import math

# Données
D = 1200
S = 50
H = 2

# Calcul EOQ
EOQ = math.sqrt((2 * D * S) / H)

# Coût total minimal
cost_total = (D / EOQ) * S + (EOQ / 2) * H

print("Quantité optimale (EOQ) =", round(EOQ, 2))
print("Coût total minimal =", round(cost_total, 2))