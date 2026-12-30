"""Zoom lens, 5 elements, 6.071 to 12.065 mm, f/2.89 to 4.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (8.42, 3.47, 2.86),
    2: (5.1, 8.29, 1.33),
    3: (1.46, 12.92, 0.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000984126, -1.87411e-05, 3.49505e-06, 0.0),
    6: (0.0, 0.000742301, -3.81867e-05, 6.23611e-06, 0.0),
    8: (0.0, -0.00103059, -3.70672e-05, 1.3303e-07, -3.18164e-07),
    9: (0.0, 0.00012268, 3.61206e-05, -1.91324e-05, 1.13751e-06),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (47.403, 1.0, 1.497),  # 1
        (6.426, 2.59, None),
        (INF, 12.5, 1.7859),
        (INF, 0.1, None),
        (45.064, 1.2, 1.58423),  # 5
        (41.299, d6, None),
        (INF, 0.5, None),
        (4.982, 2.86, 1.7433),
        (-19.763, 0.3, None),
        (10.671, 0.8, 1.78472),  # 10
        (3.312, d11, None),
        (INF, 2.0, 1.51633),
        (-9.083, d13, None),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),  # 15
        (INF, 0.8, 1.51633),
        (INF, 1.02, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6865026B2/example-3")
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
