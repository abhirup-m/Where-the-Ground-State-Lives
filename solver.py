import numpy as np
from matplotlib import pyplot as plt

import matplotlib as mpl

mpl.rcParams.update({
    # Figure
    "figure.facecolor": "white",
    "axes.facecolor": "#E5E5E5",
    "axes.edgecolor": "white",

    # Grid
    "axes.grid": True,
    "grid.color": "white",
    "grid.linestyle": "-",
    "grid.linewidth": 1.2,

    # Ticks
    "xtick.color": "#555555",
    "ytick.color": "#555555",
    "xtick.direction": "out",
    "ytick.direction": "out",

    # Lines
    "lines.linewidth": 3.0,
    "lines.color": "#1f77b4",

    # Fonts
    "font.size": 12,
    "axes.labelsize": 14,
    "axes.labelcolor": "#555555",
    "text.color": "#555555",

    # Remove top/right spines
    "axes.spines.top": False,
    "axes.spines.right": False,
})
import io
import base64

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
        hamiltonian[i, i+1] = -0.5/deltax**2
        hamiltonian[i+1, i] = -0.5/deltax**2
    E, X = np.linalg.eigh(hamiltonian)
    return E, X, Vx


def stateVisualiser(
        potential="x**2",
        xlims=(-10, 10),
        deltax = 0.1
        ):
    V = lambda x: eval(str(potential))
    E, X, Vx = hamiltonian(V, xlims, deltax)
    gstate = X[:, 0]
    gstatePrime = (gstate[1:] - gstate[:-1])/deltax
    plt.plot(np.arange(min(xlims), max(xlims), deltax), gstate)
    plt.plot(np.arange(min(xlims), max(xlims), deltax)[:-1], gstatePrime)
    plt.plot(np.arange(min(xlims), max(xlims), deltax), Vx * max(gstate) / max(Vx), ls="--", lw=2)
    plt.xlabel("x")
    plt.ylabel("$\psi(x)$")
    buf = io.StringIO()
    plt.savefig(buf, format='svg')
    plt.close()
    return buf.getvalue()
