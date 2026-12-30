"""Zoom lens for a digital camera, 6 elements, 3.3 to 9.4 mm, f/2.1 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.16  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (15.193, 0.8, 2.0013),
    2: (5.903, 2.613, 2.0013),
    3: (0.4, 5.677, 2.0021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.0002616, 4.689e-05, -7.1229e-06, 8.5206e-07, -2.6007e-08),
    6: (0.0, -0.0013287, 9.3286e-05, -2.3576e-05, 2.4749e-06, -9.9213e-08),
    12: (0.0, -0.00062363, -0.00051179, 0.00042847, -0.00010578, 9.4595e-06),
    13: (0.0, 0.0015534, -0.00096434, 0.00057132, -0.00013168, 1.1264e-05),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (8.49, 0.5, 1.6228),  # 1
        (4.576, 1.259, None),
        (9.683, 0.4, 1.7545),
        (4.382, 1.234, None),
        (14.281, 2.431, 1.84666),  # 5
        (59.441, d6, None),
        (INF, 0.4, None),
        (6.06, 1.552, 1.48749),
        (16.99, 0.1, None),
        (5.33, 4.192, 1.48749),  # 10
        (-4.88, 0.176, None),
        (-4.207, 2.363, 1.84666),
        (-8.306, d13, None),
        (INF, 4.2, 1.54426),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-2")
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
