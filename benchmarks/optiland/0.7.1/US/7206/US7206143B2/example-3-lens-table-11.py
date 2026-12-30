"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-13.3576, -0.019824, -0.0057656, -0.0075488, 0.0),
    4: (0.1911, -0.0096408, 0.019505, 0.0027521, 0.0),
    6: (-24.7942, 0.015258, -0.0016199, 0.00054007, 0.0),
    7: (-1.5005, 0.0022962, -0.0020233, 0.0013299, 0.0),
    8: (-2.6822, -0.01474, -0.00052372, 0.00032137, -1.6414e-05),
    9: (-3.1089, -0.013381, -0.00030394, 0.00010577, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (6.058, 1.5603, 1.51633),
    (-1.8365, 0.5244, None),
    (-1.8113, 0.6, 1.6727),
    (60.9001, 0.3011, None),  # 5
    (-3.4702, 1.2135, 1.65844),
    (-2.0141, 0.2, None),
    (1.9471, 1.0, 1.52542),
    (1.6329, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.3681, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-3-lens-table-11")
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
