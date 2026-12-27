"""US9274319B2/example-10: miniature camera lens, 5 elements, 3.787 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.787 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (1.37237, 0.629, (1.54488, 54.87)),
    (40.94323, 0.107, None),
    (-2.42531, 0.263, (1.6335, 23.62)),
    (-14.34654, 0.262, None),  # 5
    (4.70449, 0.263, (1.6335, 23.62)),
    (7.26101, 0.379, None),
    (-1.93091, 0.524, (1.54488, 54.87)),
    (-1.05748, 0.487, None),
    (-17.10748, 0.354, (1.54488, 54.87)),  # 10
    (1.66415, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.508, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.84775352, -5.3698504e-02, -1.8831936e+00, 2.0043831e+01, -8.2375712e+01, 1.7513885e+02, -1.7046817e+02, -3.7339803e+01, 2.5511754e+02, -1.7506591e+02, -9.8664022e+01, 2.0411615e+02, -1.0848395e+02, 1.9933129e+01),
    3: (-11.000025, 1.6825073e-01, -2.9174159e+00, 1.2386011e+01, 7.4695951e-01, -1.2439597e+02, 2.851834e+02, -7.3514887e+01, -4.4104034e+02, 1.3687051e+02, 1.2338127e+03, -1.954046e+03, 1.2035392e+03, -2.7684575e+02),
    4: (-7.2639159, 3.4617175e-01, -5.015665e-01, 3.4610293e+00, -2.9001799e+01, 1.0344992e+02, -1.7365371e+02, 1.2135184e+02, -5.1109079e+00, 1.3651562e+01, -7.9638254e+01, 3.7638765e+01, 2.3573249e+01, -1.54382e+01),
    5: (-8.7517405, -3.4527076e-02, 1.1228866e+00, -2.7676352e+00, 9.8206775e+00, -3.4533537e+01, 6.0399794e+01, -3.5782087e+01, -1.9530289e+01, 3.2467596e+01, -4.0576659e+01, 8.2018395e+01, -7.6641371e+01, 2.4220415e+01),
    6: (-10.1874099, -1.7600375e-01, 6.3734471e-01, -1.0678397e+00, -1.0318248e+01, 4.9393561e+01, -9.5355412e+01, 1.0523194e+02, -9.5889367e+01, 4.385414e+01, 1.6570896e+02, -3.9009284e+02, 3.2616441e+02, -9.8486498e+01),
    7: (5.4045096, -1.6377765e-02, 6.4421351e-02, -1.5731771e+00, 5.0679248e+00, -1.1794908e+01, 2.1452518e+01, -2.1651807e+01, 1.2003984e+00, 1.1511462e+01, 1.1899116e+01, -3.5946229e+01, 2.6147642e+01, -6.4856933e+00),
    8: (0.5373747, -2.3553117e-01, -9.841072e-02, 1.4293475e+01, -9.0410031e+01, 2.9363395e+02, -5.6556495e+02, 6.2919506e+02, -3.0491989e+02, -1.1357924e+02, 2.2564836e+02, -9.4773399e+01, 1.2316178e+00, 5.6112986e+00),
    9: (-1.96625265, 2.6395741e-01, -1.5064896e+00, 4.2442333e+00, -7.9335273e+00, 9.6139187e+00, -6.2026167e+00, 1.9554636e+00, -2.91267e+00, 4.4319463e+00, -1.417626e+00, -1.4819919e+00, 1.19208e+00, -2.4355517e-01),
    10: (-11.000021, -3.6451914e-01, 1.9334961e-01, 1.8433518e-01, 5.5319481e-02, -3.0073691e-01, -1.6103232e-01, 5.9483677e-01, -4.7573648e-01, 1.8309663e-01, -2.9725909e-02, -4.6936433e-03, 3.2398074e-03, -4.7129506e-04),
    11: (-1.47000612, -6.262551e-01, 4.7172735e-01, 3.0255541e-01, -6.5541797e-01, 4.0679948e-01, -1.263657e-01, 2.4442983e-02, 6.8171257e-03, -2.0687375e-02, 1.7142438e-02, -7.3290023e-03, 1.654593e-03, -1.5657508e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-10")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
