"""Zoom lens, 15 elements, 4.629 to 33.312 mm, f/1.676 to 2.923. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d14, d22, d27, d30
    1: (1.0, 35.0, 12.4, 2.0, 3.161178),
    2: (28.37, 7.63, 8.411, 5.989, 3.160709),
    3: (30.0, 6.0, 8.522, 5.878, 3.160766),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.222626, 2.85535e-05, 7.24352e-09, -2.88411e-10),
    11: (0.222626, -2.85535e-05, -7.24352e-09, 2.88411e-10),
    16: (-0.240678, -1.50534e-05, -1.3633e-08, 0.0),
    17: (-0.240678, 1.50534e-05, 1.3633e-08, 0.0),
    26: (-1.40484, -3.05492e-05, 8.59011e-08, 0.0),
    27: (-1.40484, 3.05492e-05, -8.59011e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (350.0, 2.5, 1.84665),  # 1
        (49.119, 7.75, 1.49699),
        (INF, 0.2, None),
        (70.535, 4.9, 1.806),
        (700.0, 0.2, None),  # 5
        (44.11, 5.3, 1.83499),
        (136.975, d7, None),
        (136.975, 1.0, 1.83499),
        (10.146, 6.0, None),
        (-20.618, 1.35, 1.60602),  # 10
        (20.618, 1.35, None),
        (26.469, 3.6, 1.84665),
        (-26.469, 1.0, 1.83401),
        (INF, d14, None),
        (INF, 2.5, None),  # 15
        (22.941, 3.0, 1.5145),
        (-22.941, 0.8, None),
        (INF, 1.05, 1.80518),
        (60.0, 3.5, None),
        (-21.883, 1.0, 1.6968),  # 20
        (21.883, 1.8, 1.84665),
        (INF, d22, None),
        (27.698, 3.0, 1.48749),
        (-27.698, 1.0, 1.84665),
        (47.76, 1.0, None),  # 25
        (14.72, 4.5, 1.5145),
        (-14.72, d27, None),
        (INF, 20.0, 1.58913),
        (INF, 3.0, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126760B2/example-4")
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
