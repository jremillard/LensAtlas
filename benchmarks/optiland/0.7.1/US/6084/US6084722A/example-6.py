"""Zoom lens, 11 elements, 1 to 15.66 mm, f/1.65 to 2.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d16, d21, d27
    1: (0.16, 6.89, 1.82, 0.71, 0.2208161),
    2: (5.7, 1.35, 0.89, 1.64, 0.2173314),
    3: (6.76, 0.3, 1.85, 0.68, 0.1978217),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (4.96776, -0.00405089, 0.000176723, -0.000175115, 2.10926e-05),
    17: (9.0415, -0.000700032, -0.000335049, 0.000170823, -2.51122e-05),
}  # fmt: skip


def rows(d5, d13, d16, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (14.714, 0.3, 1.84666),  # 1
        (7.136, 0.99, 1.603112),
        (-51.086, 0.04, None),
        (5.92, 0.57, 1.719995),
        (12.643, d5, None),  # 5
        (7.052, 0.16, 1.882997),
        (1.416, 0.65, None),
        (-3.882, 0.14, 1.804),
        (11.703, 0.11, None),
        (3.449, 0.58, 1.84666),  # 10
        (-8.202, 0.06, None),
        (-5.905, 0.14, 1.772499),
        (95.839, d13, None),
        (INF, 3.5, None),
        (6.9, 0.62, 1.583126),  # 15
        (-116.6, d16, None),
        (10.882, 0.53, 1.583126),
        (-14.798, 0.03, None),
        (5.139, 0.18, 1.84666),
        (2.813, 0.92, 1.48749),  # 20
        (-10.734, d21, None),
        (INF, 0.35, 1.51633),
        (INF, 0.71, None),
        (INF, 0.24, 1.55),
        (INF, 3.54, 1.58913),  # 25
        (INF, 0.43, 1.52),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084722A/example-6")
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
