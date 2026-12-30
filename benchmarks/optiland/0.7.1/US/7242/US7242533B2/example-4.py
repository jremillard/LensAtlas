"""Zoom lens, 7 elements, 17.6 to 50.01 mm, f/3.56 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.88  # no value depends on it

POSITIONS = {  # d6, d15
    1: (40.64, 29.73),
    2: (20.09, 38.99),
    3: (1.28, 63.08),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (3.078, 4.74671e-05, -1.53486e-07, 2.05563e-10),
    4: (-0.434, 3.99175e-05, -1.74455e-07, -4.22291e-10),
    15: (-0.33, 6.04462e-05, 1.92918e-07, 4.15648e-10),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (87.517, 1.8, 1.58913),  # 1
        (15.319, 4.23, None),
        (44.338, 2.4, 1.52542),
        (17.169, 5.72, None),
        (22.828, 3.61, 1.6727),  # 5
        (48.349, d6, None),
        (INF, 0.8, None),
        (23.224, 4.19, 1.65844),
        (INF, 5.67, None),
        (-36.893, 2.03, 1.76182),  # 10
        (74.746, 0.3, None),
        (21.207, 4.0, 1.48749),
        (-46.231, 4.62, None),
        (-84.886, 2.5, 1.52542),
        (-64.507, d15, None),  # 15
        (INF, 0.62, 1.51633),
        (INF, 1.21, None),
        (INF, 0.45, 1.542),
        (INF, 2.8, 1.54424),
        (INF, 0.15, None),  # 20
        (INF, 0.76, 1.5231),
        (INF, 1.06, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7242533B2/example-4")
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
