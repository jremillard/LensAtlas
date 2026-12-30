"""Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.51 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (12.84927, 3.0, 0.5, 1.66844),
    2: (4.77463, 8.12568, 0.5, 1.728795),
    3: (2.0, 13.33737, 0.5, 1.734023),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00026055, 2.4879e-05, -1.7356e-06, 3.7237e-08),
    8: (0.0, -0.00048239, -1.3488e-07, 3.7095e-07, -3.4605e-08),
    13: (0.0, -0.000747, 1.3414e-06, -9.1025e-09, -1.7156e-09),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (18.4649, 1.0, 1.801),  # 1
        (5.7101, 2.4859, None),
        (300.0, 0.9, 1.6935),
        (10.0496, 0.2, None),
        (8.3439, 1.8232, 1.80518),  # 5
        (33.8392, d6, None),
        (INF, 1.0, None),
        (14.7277, 2.8383, 1.58913),
        (-10.934, 0.3, None),
        (4.2185, 2.3364, 1.6968),  # 10
        (9.1355, 0.5, 1.84666),
        (2.9663, d12, None),
        (-24270.0, 1.7314, 1.58913),
        (-7.225, d14, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.0, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515804B2/embodiment-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
