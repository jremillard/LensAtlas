"""US10222592B1/embodiment-1: miniature camera lens, 6 elements, 3.801 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.801 / 2.1
HALF_FIELD = 38.235

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.379, 0.24, (1.6355, 23.97)),
    (1.723, 0.048, None),
    (1.778, 0.598, (1.5445, 55.99)),
    (-12.027, 0.502, None),  # 5
    (-35.247, 0.309, (1.6613, 20.37)),
    (7.796, 0.242, None),
    (-2.458, 0.811, (1.5445, 55.99)),
    (-1.324, 0.03, None),
    (2.735, 0.23, (1.713, 53.94)),  # 10
    (3.522, 0.997, None),
    (-2.821, 0.24, (1.713, 53.94)),
    (6.592, 0.139, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.7051, -6.8886e-03, -4.6134e-02, -4.1424e-02, 6.2695e-02, 2.7995e-02, -1.1692e-01, 6.586e-02),
    3: (-5.8133, -1.3617e-02, -4.1146e-02, -7.0812e-02, 1.0699e-01, -3.7518e-02, -2.9775e-02, 2.4927e-02),
    4: (-4.5072, 5.1391e-02, 1.2103e-02, -3.1864e-02, 3.9782e-02, -6.847e-03, -9.8506e-03, 4.6814e-03),
    5: (0.0, -4.1914e-02, 6.7563e-03, 4.1676e-02, -3.8708e-02, 2.0857e-02, -1.9939e-02, 7.6414e-03),
    6: (0.0, -2.4674e-01, -1.1264e-02, 5.0201e-02, -8.1479e-02, 4.7944e-03, 7.0267e-02, -3.6213e-02),
    7: (0.0, -1.804e-01, 4.536e-02, -1.3034e-02, 1.3566e-03, 2.7149e-03, -9.4761e-04, 9.4154e-04),
    8: (2.3712, 3.8442e-02, -2.2965e-02, 1.5131e-02, 5.7201e-04, -2.1773e-03, 1.7818e-04, 9.8868e-04),
    9: (-1.9702, -6.3929e-02, 4.8788e-03, 4.732e-03, -9.1783e-04, -1.3271e-04, 3.8626e-04, -6.6584e-05),
    10: (0.0, -3.3997e-02, 1.2187e-03, -4.8235e-04, -2.5819e-04, -3.9215e-06, 1.8397e-05, -5.5012e-06),
    11: (0.0, -1.465e-02, -1.2119e-03, 1.5806e-04, -5.8902e-05, -2.5209e-05, -1.5457e-07, 1.1965e-06),
    12: (-8.1722, -3.2507e-02, 4.8425e-03, 4.9378e-04, -9.6168e-05, -1.1429e-05, -5.7813e-07, 6.5176e-07),
    13: (4.7125, -3.6638e-02, 3.3663e-03, -6.3639e-06, -3.1883e-05, -6.5078e-06, -8.2518e-08, 1.1337e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10222592B1/embodiment-1")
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
