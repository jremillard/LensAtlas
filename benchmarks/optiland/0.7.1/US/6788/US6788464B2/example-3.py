"""Zoom lens, 15 elements, 28.93 to 101.46 mm, f/4.16 to 5.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d17, d22, d28
    1: (2.43, 15.1, 0.92, 9.23, 38.397876),
    2: (9.76, 7.5, 4.41, 5.74, 52.185601),
    3: (27.02, 0.86, 6.42, 3.73, 55.066279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (0.0, 7.03758e-06, 6.37933e-09, 7.45372e-11, 3.19869e-13),
}  # fmt: skip


def rows(d5, d13, d17, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (149.986, 1.5, 1.84666),  # 1
        (62.807, 6.75, 1.622992),
        (-687.901, 0.2, None),
        (40.254, 5.38, 1.712995),
        (113.21, d5, None),  # 5
        (120.661, 1.2, 1.834),
        (13.182, 4.93, None),
        (-60.749, 1.1, 1.804),
        (48.307, 0.16, None),
        (23.298, 3.35, 1.84666),  # 10
        (-63.551, 1.03, None),
        (-37.174, 1.0, 1.772499),
        (136.041, d13, None),
        (INF, 0.39, None),
        (26.22, 1.0, 1.84666),  # 15
        (13.48, 4.09, 1.603112),
        (-49.033, d17, None),
        (26.427, 2.8, 1.749497),
        (50.82, 2.34, None),
        (-45.974, 2.47, 1.805181),  # 20
        (-13.593, 1.0, 1.72),
        (80.11, d22, None),
        (138.377, 4.0, 1.583126),
        (-31.298, 0.15, None),
        (79.528, 6.59, 1.518229),  # 25
        (-19.312, 0.97, None),
        (-18.204, 1.4, 1.805181),
        (-132.609, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6788464B2/example-3")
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
