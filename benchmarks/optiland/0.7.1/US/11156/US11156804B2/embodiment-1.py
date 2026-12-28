"""US11156804B2/embodiment-1: miniature camera lens, 6 elements, 3.565 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.565 / 2.1
HALF_FIELD = 39.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.459, 0.22, (1.671, 19.243)),
    (1.137, 0.099, None),
    (1.861, 0.235, (1.545, 55.987)),
    (3.068, 0.032, None),  # 5
    (2.132, 0.579, (1.538, 74.703)),
    (-50.11, 0.617, None),
    (-9.224, 0.3, (1.545, 55.987)),
    (-3.153, 0.368, None),
    (-0.824, 0.241, (1.636, 23.972)),  # 10
    (-1.028, 0.03, None),
    (2.257, 0.899, (1.713, 53.867)),
    (1.489, 0.771, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1158, -1.268e-01, 1.8242e-01, -2.8036e-01, 2.2979e-01, 6.8298e-02, -2.0316e-01, 8.6813e-02),
    3: (-2.0316, -1.7216e-01, 2.6347e-01, -1.4723e-01, -2.7674e-01, 2.3663e-01, 3.4845e-01, -2.5979e-01),
    4: (1.9577, -1.0353e-01, 2.531e-01, -1.3905e-01, -5.4321e-01, 7.231e-02, 7.9201e-01, -4.7549e-01),
    5: (0.0, 9.9807e-02, 2.6391e-01, -4.6561e-01, 6.5724e-02, 1.0903e-01, 0.0, 0.0),
    6: (3.3846, 1.0159e-02, -6.2209e-02, -5.1553e-02, -9.6318e-02, 9.3847e-02, 6.5329e-02, -1.1754e-01),
    7: (0.0, -8.273e-02, 7.7857e-03, -1.549e-01, 1.1325e-01, -1.6631e-02, -2.5957e-02, 0.0),
    8: (0.0, -1.2517e-01, 1.8103e-03, -6.7631e-02, 2.8674e-04, 1.9848e-02, -4.9449e-02, 3.8336e-02),
    9: (5.2816, -9.7395e-02, 5.1089e-02, 1.6339e-02, -1.8301e-02, 1.2975e-02, 1.1769e-02, -1.0341e-02),
    10: (-3.9192, -9.9624e-02, 4.5545e-02, -2.5923e-02, 1.5736e-02, 1.1792e-02, -1.1571e-02, -3.5945e-04),
    11: (-3.4848, -9.5627e-03, -3.0467e-02, 8.6144e-03, 1.5463e-03, 7.749e-04, 5.9042e-04, 1.708e-04),
    12: (-17.857, -1.0256e-01, 1.1531e-02, 6.2006e-04, 3.8757e-04, 1.9202e-05, -2.5367e-05, 4.7747e-07),
    13: (-7.4009, -4.8782e-02, 1.0488e-02, -1.8206e-03, 1.2298e-04, 5.9902e-07, -1.3836e-07, -3.561e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11156804B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
