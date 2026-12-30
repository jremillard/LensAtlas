"""Projection lens, 4 elements, 9.356 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.47  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.072164, 0.0068281, -0.00041056, 5.7267e-05, -3.1095e-06, 1.2275e-07),
    2: (0.921134, 0.00053368, 0.00011657, -1.4307e-06, -1.8543e-07, 1.9921e-08),
    4: (-0.36246, -0.0026431, 0.00012309, -4.7108e-06, -3.5078e-07, 3.6732e-08),
    5: (-46.0948, -0.0029246, 0.00017328, 1.3165e-05, -2.9203e-06, 1.7089e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.898908, 3.278817, 1.830506),  # 1
    (-7.000298, 0.1, None),
    (INF, 0.1, None),
    (4.263075, 3.064674, 1.743267),
    (-13.06377, 0.19138, None),  # 5
    (-109.5523, 1.119564, 1.784603),
    (4.023385, 6.941096, None),
    (7.621422, 3.1885, 1.751427),
    (28.76166, 0.38813, None),
    (INF, 0.4, 1.508469),  # 10
    (INF, 0.306, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8363327B2/example-1")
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
