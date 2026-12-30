"""Zoom lens, 12 elements, 1 to 20.11 mm, f/1.65 to 3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d18, d23, d30
    1: (0.17, 8.63, 4.52, 0.91, 0.169902),
    2: (7.15, 1.65, 3.23, 2.2, 0.178668),
    3: (8.48, 0.32, 4.51, 0.91, 0.165648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (19.4379, -0.00381411, -9.99124e-05, 2.43876e-05, -1.61899e-05, 1.80718e-06),
    19: (-1.62724, -0.000503929, 2.06087e-05, -2.10942e-06, 1.96652e-07, -1.14479e-07),
}  # fmt: skip


def rows(d6, d13, d18, d23, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (14.376, 0.39, 1.84666),  # 1
        (8.937, 0.26, None),
        (13.255, 0.92, 1.43387),
        (-30.689, 0.04, None),
        (6.736, 0.99, 1.603112),  # 5
        (35.677, d6, None),
        (10.687, 0.16, 2.0033),
        (1.632, 0.63, None),
        (-4.082, 0.14, 1.772499),
        (31.587, 0.07, None),  # 10
        (3.679, 0.68, 1.84666),
        (-3.105, 0.12, 1.804),
        (19.623, d13, None),
        (INF, 1.59, None),
        (-5.329, 0.18, 1.696797),  # 15
        (-21.77, 0.29, None),
        (11.762, 0.71, 1.583126),
        (-5.198, d18, None),
        (5.75, 0.57, 1.583126),
        (-25.489, 0.27, None),  # 20
        (11.211, 0.18, 1.84666),
        (3.927, 0.87, 1.48749),
        (-7.44, d23, None),
        (INF, 0.28, 1.51633),
        (INF, 0.9, None),  # 25
        (INF, 0.24, 1.55),
        (INF, 0.28, 1.52),
        (INF, 3.54, 1.58913),
        (INF, 0.14, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7312932B2/embodiment-2")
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
