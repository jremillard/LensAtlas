"""Miniature camera lens, 3 elements, 4.3 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.36328, -0.0291573, -0.090662, 0.322022, -0.448135),
    3: (-7.34566, -0.215741, 0.14133, -0.0644475, -0.0539275),
    4: (-1.86401, -0.0836802, 0.231629, -0.124118, -0.106237),
    5: (-4.37845, 0.0512446, 0.0143519, 0.00329615, -0.00541625),
    6: (-3.48784, 0.00368468, -0.00339763, 0.00161815, -0.000244196),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (3.3, 1.3, 1.63246),
    (-1.8, 0.35, None),
    (-0.698, 0.9, 1.6932),
    (-1.969, 0.2, None),  # 5
    (2.209, 1.3, 1.49171),
    (10.171, 0.93, None),
    (INF, 0.75, 1.51633),
    (INF, 0.855229, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-28")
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
