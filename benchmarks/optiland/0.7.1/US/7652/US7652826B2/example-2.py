"""Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.71 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (12.16, 6.01, 1.3),
    2: (4.3, 6.06, 5.4),
    3: (0.49, 6.06, 13.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000675522, 1.7946e-05, -1.93173e-06, 4.14591e-08),
    6: (-0.452, -2.82467e-05, 1.96831e-05, 2.0852e-07, 0.0),
    10: (0.0, 0.00106303, 3.27588e-05, -2.57123e-06, 2.03117e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-23.597, 0.7, 1.883),  # 1
        (6.226, 1.43, None),
        (12.104, 1.52, 1.84666),
        (-450.803, d4, None),
        (INF, 0.0, None),  # 5
        (5.814, 2.4, 1.61772),
        (-10.102, 0.5, 2.00069),
        (28.851, 0.25, None),
        (8.468, 2.15, 1.51742),
        (-12.126, d10, None),  # 10
        (-3.573, 1.0, 1.618),
        (-6.653, d12, None),
        (INF, 0.84, 1.53996),
        (INF, 0.26, None),
        (INF, 0.49, 1.51633),  # 15
        (INF, 0.58, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7652826B2/example-2")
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
