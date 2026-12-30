"""Miniature camera lens, 4 elements, 2.1 mm, f/1.322. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.0, -0.00538, 0.13325, -1.29685, 2.05225, -1.36708),
    4: (-1.0, -0.13915, -0.59615, 3.09691, -4.37609, 2.11171),
    5: (-1.0, 0.23165, -1.38669, 10.26877, -23.4953, 23.5433),
    6: (-1.82226, 0.20244, -0.61768, 1.67688, -3.47853, 2.51798),
    7: (-5.15824, -0.23833, -0.91518, 4.20026, -6.60408, 3.18797),
    9: (-5.32059, -0.49449, 0.88575, -0.83834, 0.37631, -0.067),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.102, None),  # 1
    (0.964, 0.694, 1.526),
    (2.477, 0.203, None),
    (-4.013, 0.185, 1.613),
    (-2.653, 0.243, None),  # 5
    (-1.153, 0.5, 1.535),
    (-0.467, 0.1, None),
    (1.466, 0.148, 1.535),
    (0.428, 0.5, None),
    (INF, 0.107, 1.508),  # 10
    (INF, 0.1, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11092781B2/example-3")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
