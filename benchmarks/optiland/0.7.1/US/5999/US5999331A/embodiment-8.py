"""Zoom lens, 4 elements, 23.2 to 43.8 mm, f/5.74 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (9.136, 5.438256),
    2: (4.562, 16.833556),
    3: (2.364, 27.17207),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00010614, 8.0984e-06, 5.1777e-08, -2.0828e-09, -3.3776e-11, 0.0),
    2: (0.0, 0.00031615, 8.0354e-06, 4.35e-07, -1.8699e-08, 3.7975e-10, 0.0),
    6: (0.0, 7.1571e-05, -4.1851e-07, 4.0008e-07, -2.5565e-08, 5.705e-10, -4.2312e-12),
    7: (0.0, -5.0606e-06, 7.4298e-07, 1.585e-07, -8.4091e-09, 1.1539e-10, -3.4681e-13),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-14.97, 1.7, 1.84506),  # 1
        (-20.32, 3.577, None),
        (70.758, 3.283, 1.48749),
        (-8.812, 1.0, None),
        (INF, d5, None),  # 5
        (-26.729, 2.5, 1.62017),
        (-17.038, 3.584, None),
        (-8.69, 0.8, 1.6942),
        (-65.045, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999331A/embodiment-8")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
