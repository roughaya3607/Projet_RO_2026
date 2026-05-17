from ortools.linear_solver import pywraplp

# Données
lambda_rate = 5
mu_rate = 8

# Création solver
solver = pywraplp.Solver.CreateSolver('GLOP')

# Variable
rho = solver.NumVar(0, solver.infinity(), 'rho')

# Contrainte
solver.Add(rho * mu_rate == lambda_rate)

# Fonction objectif
solver.Minimize(rho)

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    rho_value = rho.solution_value()
    Lq = (rho_value ** 2) / (1 - rho_value)
    Wq = Lq / lambda_rate

    print("ρ =", round(rho_value, 3))
    print("Lq =", round(Lq, 3))
    print("Wq =", round(Wq * 60, 2), "minutes")