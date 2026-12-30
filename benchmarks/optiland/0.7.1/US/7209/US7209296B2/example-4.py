"""Zoom lens, 4 elements, 6.015 to 17.344 mm, f/3.11 to 5.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (12.9832, 8.3569),
    2: (4.143, 13.0706),
    3: (1.4, 17.3669),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.3732, 0.00011763, 7.6055e-06),
    6: (0.0, -0.00048314, -1.8704e-05),
    7: (0.0, 0.0054417, -0.00014828),
    8: (0.0, 0.0087473, -0.00023686),
    9: (0.0, 0.0038519, 9.6677e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (54.1696, 1.0, 1.7432),  # 1
        (4.8359, 1.6143, None),
        (6.5785, 1.6421, 1.84666),
        (9.7896, d4, None),
        (INF, -0.3, None),  # 5
        (4.488, 2.0086, 1.497),
        (-5.2355, 0.6212, None),
        (-4.2761, 2.5138, 1.68893),
        (-12.1262, d9, None),
        (INF, 0.96, 1.54771),  # 10
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209296B2/example-4")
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
