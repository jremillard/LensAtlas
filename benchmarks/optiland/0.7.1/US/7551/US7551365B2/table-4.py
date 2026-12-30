"""Zoom lens, 5 elements, 4.8 to 13.68 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d4, d9, d13
    1: (4.642, 4.315, 2.384, 0.5391),
    2: (1.238, 3.41, 6.693, 0.4212),
    3: (1.251, 0.85, 9.24, 0.5069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5478, -1.3626e-13, 6.675e-05, -7.2294e-06, 2.5478e-07),
    3: (-0.4176, -0.00058212, -0.00014765, 3.2005e-05, -1.4571e-07),
    4: (-0.7003, -0.00062275, -0.00020603, 6.6839e-05, -1.1119e-06),
    6: (-0.4622, 0.0041894, 0.0025944, -0.00026155, 0.00038769),
    7: (-0.3843, 0.013565, 0.0059339, -0.0025111, 0.0017132),
    10: (-1.0, -0.0095264, 0.00050957, 3.8019e-05, -3.3353e-06),
    11: (0.6999, -0.0087471, 0.00016765, 5.7223e-05, -3.0914e-06),
}  # fmt: skip


def rows(d2, d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (85.182, 0.8, 1.806),  # 1
        (5.377, d2, None),
        (5.856, 1.136, 1.821),
        (9.185, d4, None),
        (INF, 0.1, None),  # 5
        (2.577, 1.265, 1.589),
        (-13.859, 0.307, None),
        (10.811, 0.9, 1.847),
        (2.706, d9, None),
        (177.531, 1.345, 1.821),  # 10
        (-21.12, 1.806, None),
        (INF, 0.5, 1.517),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7551365B2/table-4")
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
