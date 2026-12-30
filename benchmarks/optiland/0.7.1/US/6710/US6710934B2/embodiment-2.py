"""Zoom lens, 7 elements, 5.9 to 17.06 mm, f/2.79 to 4.81. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12, d14
    1: (16.375, 5.535, 2.584, 1.707891),
    2: (5.429, 11.342, 3.269, 1.707295),
    3: (2.471, 17.988, 2.632, 1.702983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.524595, -4.27005e-05, 4.98214e-06, -1.27066e-07, -3.65007e-10),
    6: (-3.918027, -0.00022715, -2.05677e-05, -6.76607e-08, -3.48492e-08),
    11: (-683.25972, 0.000511578, -5.51033e-05, 2.85737e-06, -6.07086e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (86.836, 1.3, 1.751),  # 1
        (5.192, 1.9, None),
        (8.969, 1.9, 1.847),
        (19.527, d4, None),
        (INF, 0.65, None),  # 5
        (8.908, 2.72, 1.515),
        (-13.185, 0.13, None),
        (12.139, 1.97, 1.804),
        (-5.374, 0.6, 1.648),
        (4.841, d10, None),  # 10
        (46.665, 1.63, 1.515),
        (-18.405, d12, None),
        (INF, 2.35, 1.517),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-2")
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
