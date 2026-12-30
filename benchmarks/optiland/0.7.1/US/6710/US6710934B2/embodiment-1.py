"""Zoom lens, 7 elements, 5.91 to 17.1 mm, f/2.84 to 5.01. Optiland 0.7.1.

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
    1: (14.504, 5.275, 2.589, 1.708441),
    2: (5.277, 11.341, 3.081, 1.704107),
    3: (2.45, 18.365, 2.611, 1.694106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.623771, -3.31139e-05, 4.79755e-06, -2.1907e-07, 1.09278e-09),
    6: (-3.87469, -0.000281393, -3.64877e-05, -1.17607e-06, 3.06879e-08),
    7: (0.030886, 1.57658e-06, -1.1092e-05, -1.79964e-06, 1.20179e-07),
    12: (-23.847538, -0.000638389, 2.49517e-05, -3.34747e-07, -1.01431e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (97.862, 1.5, 1.806),  # 1
        (4.805, 1.46, None),
        (8.013, 2.15, 1.847),
        (21.56, d4, None),
        (INF, 0.65, None),  # 5
        (8.409, 2.72, 1.515),
        (-10.781, 0.18, None),
        (13.183, 1.88, 1.804),
        (-5.427, 0.6, 1.648),
        (4.705, d10, None),  # 10
        (83.143, 1.66, 1.515),
        (-14.852, d12, None),
        (INF, 2.35, 1.517),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-1")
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
