"""US10795124B2/embodiment-2: miniature camera lens, 6 elements, 4.038 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.038 / 2.2
HALF_FIELD = 43.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (2.448, 0.35, (1.618, 63.4)),
    (7.828, 0.035, None),
    (2.445, 0.23, (1.6713, 19.24)),
    (1.932, 0.444, None),  # 5
    (-19.069, 0.23, (1.6713, 19.24)),
    (10.185, 0.05, None),
    (10.727, 0.589, (1.7292, 54.68)),
    (-5.348, 0.854, None),
    (18.17, 0.501, (1.5352, 56.09)),  # 10
    (-2.575, 0.83, None),
    (-1.846, 0.3, (1.5352, 56.09)),
    (6.721, 0.134, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.037579, 2.2355e-02, -5.5871e-03, 2.3048e-02, 8.3149e-03, -1.8464e-02, 1.2894e-02, 0.0),
    3: (-150.0, 5.6148e-02, -1.0897e-02, 3.2121e-02, 2.5041e-02, -2.4372e-02, -4.3586e-02, 4.4106e-02),
    4: (1.0063, -6.9901e-02, 2.7698e-02, 2.0755e-02, -1.9625e-02, -1.8131e-02, 2.3978e-03, 2.7189e-03),
    5: (0.0, -7.421e-02, 9.8313e-03, 1.353e-02, -8.8266e-03, -1.4235e-02, 1.4624e-03, 4.0618e-04),
    6: (0.0, -5.5121e-02, -2.9694e-02, 2.3526e-03, -8.1786e-03, -8.4735e-03, 2.9688e-04, 6.121e-03),
    7: (57.438, -8.3082e-02, 2.3153e-02, 3.5935e-03, -1.2788e-02, 6.2894e-03, -1.1363e-03, 0.0),
    8: (3.8948, -8.0782e-02, 3.9188e-02, -2.9348e-03, -6.3206e-04, 7.5048e-04, -2.1374e-04, 7.9929e-05),
    9: (-4.9371, -6.1783e-02, -1.9354e-04, -3.1255e-03, 4.1142e-03, -1.6312e-03, 4.8024e-05, 3.9832e-04),
    10: (83.046, -2.9596e-02, 5.2517e-03, -3.4677e-03, 9.9842e-05, -5.4477e-06, 1.3223e-05, -1.2377e-06),
    11: (-0.51978, 2.4828e-02, 6.6614e-03, -2.1155e-03, 2.2854e-04, -5.7291e-06, -5.4446e-07, 2.1355e-09),
    12: (-3.5512, -3.215e-02, 7.086e-03, 9.5422e-05, -6.8479e-05, -5.8175e-06, 1.4025e-06, -5.7851e-08),
    13: (3.5524, -3.0375e-02, 2.9673e-03, -2.4099e-04, 6.8302e-06, -4.5358e-06, 8.0787e-07, -4.2259e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10795124B2/embodiment-2")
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
