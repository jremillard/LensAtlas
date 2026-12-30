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
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-9.0288, -0.023412, -0.0008407, -0.012429, 0.0),
    4: (-1.3326, 0.0037822, 0.023627, -0.0029461, 0.0),
    6: (-227.822, 0.027845, -0.010049, 0.0021183, 0.0),
    7: (-4.2976, -9.5415e-05, 0.0027085, 0.0015866, 0.0),
    8: (-3.7754, -0.013483, -0.0010994, 0.00072599, -5.3732e-05),
    9: (-2.8435, -0.013715, 0.00092815, 2.419e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (4.4565, 1.1, 1.52542),
    (-2.1704, 0.2, None),
    (-2.8359, 0.6, 1.58423),
    (6.3875, 0.4007, None),  # 5
    (-7.2815, 0.85, 1.52542),
    (-2.9376, 0.2993, None),
    (1.7581, 1.0, 1.52542),
    (1.4377, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.1999, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-2-lens-table-10")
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
