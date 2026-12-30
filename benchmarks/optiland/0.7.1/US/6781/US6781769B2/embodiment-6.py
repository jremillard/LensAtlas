"""Zoom lens, 5 elements, 28.84 to 87.3 mm, f/5 to 15.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d10
    1: (3.5, 17.52, 6.592719),
    2: (4.0, 12.62, 24.47913),
    3: (3.2, 9.8, 55.680111),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.1635, 8.3155e-05, -1.3862e-06, 1.6141e-08, -1.1822e-10),
    3: (0.272, 0.00041278, -7.6374e-06, 2.7053e-07, -2.1736e-09),
    4: (0.0981, 0.00035805, -6.1935e-06, 2.6584e-07, -1.8535e-09),
    9: (0.0, 5.9794e-05, -6.2449e-08, 1.9474e-09, 2.4477e-12),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-34.0, 2.0, 1.52542),  # 1
        (-30.62, d2, None),
        (-9.623, 2.15, 1.58423),
        (-11.862, 0.2, None),
        (50.0, 3.54, 1.51633),  # 5
        (-8.528, 4.92, 1.84666),
        (-11.54, 0.8, None),
        (INF, d8, None),
        (-12.113, 1.5, 1.7725),
        (-209.477, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6781769B2/embodiment-6")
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
