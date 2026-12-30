"""Zoom lens, 7 elements, 5.02 to 12.01 mm, f/2.88 to 4.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (10.76, 2.43, 2.7, 1.557328),
    2: (4.41, 2.34, 7.07, 1.563862),
    3: (1.91, 2.55, 11.13, 1.569305),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.00189, 0.000623845, 3.20633e-06, 1.92007e-08, -4.78566e-09),
    6: (0.165207, -0.000664943, 1.05354e-05, -1.76516e-05, 7.92638e-07),
    9: (0.0, 0.00357839, 0.000652624, -0.000137864, 2.444e-05),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (74.098, 1.3, 1.80238),  # 1
        (3.845, 1.49, None),
        (7.209, 1.9, 1.84666),
        (23.714, d4, None),
        (INF, 0.7, None),  # 5
        (4.095, 2.2, 1.7433),
        (-18.137, 0.2, None),
        (-75.585, 0.7, 1.83243),
        (4.673, d9, None),
        (34.98, 1.2, 1.772499),  # 10
        (-55.825, d11, None),
        (11.631, 1.9, 1.48749),
        (-38.409, 0.6, None),
        (INF, 2.61, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6968128B2/embodiment-4")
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
