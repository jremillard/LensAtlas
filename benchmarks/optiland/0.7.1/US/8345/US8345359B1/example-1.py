"""Miniature camera lens, 3 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.8794, 0.09388, 0.06468, -0.3279, 1.03631, -1.29737, 0.74675, 0.0),
    2: (12.5287, 0.34115, -0.77314, 2.32642, -4.50419, 5.11871, -6.30424, 0.0),
    4: (7.7234, -0.20554, -2.88745, 17.19915, -22.92991, -14.48691, -0.00074, 0.0),
    5: (-0.8699, 0.29495, -0.87881, 1.43884, -1.36889, 0.03947, 0.60115, 0.0),
    6: (-7.7193, -0.61534, 0.37065, -0.06025, -0.0287, 0.05088, -0.03027, 0.00547),
    7: (-3.8831, -0.37384, 0.26114, -0.12224, 0.03296, -0.00508, 0.00136, -0.00035),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.665, 0.518, 1.59),  # 1
    (2.875, 0.216, None),
    (INF, 0.185, None),
    (-3.095, 1.274, 1.55),
    (-0.597, 0.051, None),  # 5
    (1.671, 0.372, 1.59),
    (0.606, 0.546, None),
    (INF, 0.61, 1.517),
    (INF, 0.05, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345359B1/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
