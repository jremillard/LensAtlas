"""US11460664B2/embodiment-3: miniature camera lens, 7 elements, 3.727 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.727 / 2.45
HALF_FIELD = 38.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.444, 0.3, (1.5445, 55.99)),
    (1.896, 0.1, None),
    (3.004, 0.371, (1.883, 40.77)),
    (12.106, 0.239, None),  # 5
    (-1.03, 0.263, (1.6713, 19.24)),
    (-1.094, 0.03, None),
    (2.37, 0.367, (1.5445, 55.99)),
    (2.795, 0.183, None),
    (11.642, 0.215, (1.9591, 17.47)),  # 10
    (3.685, 0.176, None),
    (7.126, 0.22, (1.5445, 55.99)),
    (12.657, 0.502, None),
    (-7.159, 0.793, (1.5352, 56.12)),
    (-8.94, 0.502, None),  # 15
    (INF, 0.21, (1.5163, 64.15)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.49927, -1.2422e-01, -1.364e-01, 2.3375e-01, -7.4106e-01, -2.8073e+00, 1.0236e+01, -8.1589e+00),
    3: (-1.1633, -1.5567e-01, -3.0495e-01, -3.5875e-01, 9.2364e-01, 2.7011e-01, 3.2813e+00, -5.2828e+00),
    4: (-6.8346, -4.4015e-02, -2.163e-01, 4.2349e-02, 2.9421e-01, 3.8289e-01, 1.1647e+00, -2.6189e+00),
    5: (-113.04, -1.2924e-01, -1.8601e-01, 1.586e-02, 9.3866e-02, 3.0518e-01, -2.6897e-01, -3.0451e-01),
    6: (-1.5658, 8.4832e-02, 2.2742e-01, 1.3812e-01, -5.0029e-01, 2.1738e-01, 3.8458e-01, -5.6898e-01),
    7: (-1.5632, 2.2243e-01, 2.2092e-01, 2.6738e-01, 1.0478e-01, -4.6355e-01, -9.9087e-02, 4.4139e-01),
    8: (-0.39503, -7.6208e-02, -3.3794e-03, 1.531e-03, 2.5126e-03, -2.2643e-02, 1.9355e-02, -2.9924e-03),
    9: (1.487, -9.1334e-02, -3.775e-03, -4.7507e-03, -3.9152e-03, 2.5866e-03, -1.4941e-03, 2.4531e-04),
    10: (-2.5165, -6.6502e-02, -2.4581e-02, 1.031e-02, 7.9628e-03, -2.2329e-03, 8.7321e-04, -4.3941e-04),
    11: (-38.919, -1.0086e-01, 2.2937e-02, 1.5276e-03, -1.7634e-03, 2.6919e-04, 1.6675e-04, 1.2171e-04),
    12: (-142.23, -1.016e-01, 8.8105e-03, -6.0384e-04, 1.2279e-03, 9.7414e-04, -3.6894e-05, -7.4104e-06),
    13: (-3.4046, -1.2475e-02, 9.2053e-04, 1.1985e-03, 9.0805e-05, -4.0245e-05, -3.5995e-06, -1.2335e-06),
    14: (-21.396, -1.8525e-02, 5.8953e-03, -1.3303e-04, -5.6439e-05, -8.4463e-07, 6.3529e-07, 1.1549e-08),
    15: (0.0, 8.5401e-04, -1.1517e-02, 2.4829e-03, -2.4166e-04, -2.4682e-05, 5.5741e-06, 1.6256e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460664B2/embodiment-3")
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
