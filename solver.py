import numpy as np

def hamiltonian(
        V,
        xlims,
        deltax,
        periodic=False
        ):
    Vx = np.array([V(x) for x in np.arange(min(xlims), max(xlims), deltax)])
    hamiltonian = np.zeros((len(Vx), len(Vx)))
    np.fill_diagonal(hamiltonian, Vx + 1/deltax**2)
    for i in range(len(Vx)-1):
        hamiltonian[i, i] = 1.
        hamiltonian[i, i+1] = -0.5/deltax**2
        hamiltonian[i+1, i] = -0.5/deltax**2
    return hamiltonian
