"""Zoom lens, 12 elements, 1 to 30.33 mm, f/1.65 to 3.92. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d25
    1: (0.27, 9.82, 4.43, 2.210661),
    2: (8.28, 1.82, 1.97, 4.678016),
    3: (9.8, 0.3, 4.2, 2.466976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (2.04144, 0.000686749, 0.00015791, -9.88649e-06, 2.44554e-06),
    23: (-6.24623, -0.000761255, 2.48918e-05, 8.22867e-05, -6.94856e-05),
}  # fmt: skip


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (22.442, 0.44, 1.84666),  # 1
        (8.771, 1.5, 1.622992),
        (-294.493, 0.05, None),
        (9.353, 0.82, 1.882997),
        (25.754, d5, None),  # 5
        (4.404, 0.2, 1.882997),
        (1.611, 0.97, None),
        (-4.79, 0.17, 1.693501),
        (4.417, 0.2, None),
        (3.184, 0.65, 1.84666),  # 10
        (-9.528, 0.09, None),
        (-6.009, 0.17, 1.834),
        (9.338, d13, None),
        (INF, 0.35, None),
        (9.821, 0.8, 1.583126),  # 15
        (-6.586, 0.05, None),
        (9.002, 0.62, 1.603112),
        (-8.607, 0.14, None),
        (-4.676, 0.2, 1.834807),
        (58.562, d20, None),  # 20
        (4.099, 0.17, 1.805181),
        (2.343, 1.0, 1.583126),
        (-6.259, 1.15, None),
        (INF, 0.87, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6118593A/example-4")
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
