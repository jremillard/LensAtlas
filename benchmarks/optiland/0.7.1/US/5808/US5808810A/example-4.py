"""Zoom lens, 7 elements, 5.15 to 14.935 mm, f/2.83 to 4.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d7, d8, d14, d19
    1: (1.5, 7.507, 7.489, 1.2, 4.227912),
    2: (6.17, 2.837, 5.381, 3.308, 4.227658),
    3: (7.807, 1.2, 1.2, 7.489, 4.227604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -0.00043284, -3.7824e-06, -8.5039e-08, -4.0226e-08, 1.1806e-09),
    13: (0.0, -0.00061268, 0.00010595, -3.8942e-05, 4.6817e-06, -2.0025e-07),
}  # fmt: skip


def rows(d2, d7, d8, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.9304, 3.1, 1.48749),  # 1
        (-59.3182, d2, None),
        (-80.7394, 0.8, 1.834),
        (4.9178, 1.8, None),
        (-8.6827, 0.8, 1.60311),  # 5
        (6.3033, 2.8, 1.834),
        (-16.4736, d7, None),
        (INF, d8, None),
        (5.5808, 3.9, 1.6779),
        (-98.0868, 0.15, None),  # 10
        (70.8963, 0.8, 1.7847),
        (5.2252, 0.8, None),
        (9.565, 2.3, 1.58913),
        (-14.9231, d14, None),
        (INF, 3.2222, 1.51633),  # 15
        (INF, 1.7778, 1.617),
        (INF, 1.1111, None),
        (INF, 0.8333, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808810A/example-4")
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
