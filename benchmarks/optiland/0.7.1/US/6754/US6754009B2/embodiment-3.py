"""Zoom lens, 11 elements, 3.69 to 34.83 mm, f/1.85 to 2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d20
    1: (0.67, 9.48, 4.2, 2.0, 2.032673),
    2: (5.68, 4.48, 1.52, 4.68, 2.022635),
    3: (8.74, 1.41, 4.55, 1.65, 2.053621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-4.93661, -0.00526492, 9.96493e-05, 3.82e-05, -1.02467e-05, 3.52663e-07),
    12: (-3.64162, 0.000846158, -1.57792e-05, -4.10179e-07, -3.86072e-08, 0.0),
    13: (-2.82647, -8.13232e-05, 2.83364e-05, -2.92979e-06, 4.39152e-08, 0.0),
    17: (-0.592187, -0.000114341, -2.76062e-05, -2.91028e-06, 7.55644e-07, -4.93722e-08),
}  # fmt: skip


def rows(d5, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (28.915, 0.65, 1.805181),  # 1
        (12.598, 3.87, 1.603112),
        (-88.788, 0.12, None),
        (11.051, 2.61, 1.696797),
        (34.127, d5, None),  # 5
        (24.778, 0.5, 1.772499),
        (3.451, 1.8, None),
        (-4.837, 0.58, 1.66532),
        (4.193, 1.79, 1.805181),
        (149.426, d10, None),  # 10
        (INF, 0.8, None),
        (6.008, 2.87, 1.583126),
        (-9.664, 0.12, None),
        (12.74, 1.4, 1.712995),
        (392.839, 0.5, 1.84666),  # 15
        (6.058, d16, None),
        (9.471, 1.71, 1.51633),
        (-16.47, d18, None),
        (INF, 2.96, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6754009B2/embodiment-3")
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
