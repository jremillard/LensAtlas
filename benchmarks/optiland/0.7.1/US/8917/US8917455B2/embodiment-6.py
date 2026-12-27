"""US8917455B2/embodiment-6: 7-element f/3.76 miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (-20.7452, 0.4261, (1.76802, 49.24)),
    (3.1798, 0.5199, (1.63387, 23.38)),
    (11.5413, 4.604, None),
    (2.5653, 0.7836, (1.6935, 53.21)),
    (-9.5581, 0.1627, None),
    (INF, 0.1056, None),  # stop
    (6.3829, 0.6523, (1.77377, 47.17)),
    (-16.9084, 0.3267, (1.84666, 23.78)),
    (2.6017, 0.557, None),
    (-1663.5639, 0.3688, (1.58913, 61.14)),
    (9.0733, 1.247, None),
    (-6.3464, 0.7403, (1.82114, 24.06)),
    (-4.0025, 2.2296, None),
    (INF, 0.3796, (1.51633, 64.14)),
    (INF, 0.4, None),
]

ASPHERES = {  # K, A4, A6, A8, A10
    1: (-375.93, -1.1548e-02, 2.04009e-03, -2.03463e-04, 9.13064e-06),
    3: (19.716, -8.39462e-03, 8.7409e-04, -3.16644e-05, -9.08607e-06),
    4: (-5.335, 3.95944e-02, -2.26682e-04, 1.21738e-03, -2.20735e-05),
    5: (-1.433, 5.93078e-02, -5.72481e-03, -1.00605e-05, -4.2342e-04),
    7: (0.827, 7.27634e-02, -2.04547e-02, 2.74787e-03, -2.76359e-03),
    9: (3.493, 2.51814e-02, -9.44244e-04, -9.17287e-03, -9.81182e-03),
    10: (0.0, 2.01378e-02, 2.42834e-03, -6.6111e-04, -3.37042e-05),
    11: (1.229, 2.32836e-02, 1.19434e-03, -5.32506e-05, -1.30308e-04),
    12: (-0.983, 3.30959e-03, 1.23354e-04, 0, 0),
    13: (-1.651, -8.10707e-05, -7.42911e-05, 1.46926e-05, 0),
}
CONICS = {2: -4.767}


def value(x):
    return float(np.ravel(x)[0])


def build(rows, angles):
    lens = Optic("US8917455B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {"surface_type": "even_asphere", "conic": conic, "coefficients": [0.0, *terms]}
        elif i in CONICS:
            extra = {"conic": CONICS[i]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 6,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", 4.521 / 3.76)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS, (0, 35.2835))
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
# Cut after surface 13, the paraxial focus is the back focus without the plate, in air.
y, u = build(ROWS[:13], (0,)).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
