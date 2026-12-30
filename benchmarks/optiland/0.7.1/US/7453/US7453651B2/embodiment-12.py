"""Zoom lens, 6 elements, 6.19 to 17.64 mm, f/2.85 to 5.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (11.16, 8.21, 0.56, 0.486722),
    2: (5.33, 9.8, 2.55, 0.495298),
    3: (1.78, 12.36, 5.54, 0.496355),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000782797, -7.18976e-05, 3.22348e-06, -7.59471e-08, 7.7769e-10),
    2: (0.0, 0.000190536, -8.43473e-05, -6.10606e-07, 1.61082e-07, -7.00566e-09),
    5: (0.0, -0.000706187, -3.16002e-05, 8.55596e-07, 0.0, 0.0),
    6: (0.0, 0.000856975, -3.376e-05, 1.82367e-06, 0.0, 0.0),
    11: (0.0, -0.00901811, -0.000870067, 0.000247691, -2.99488e-05, 1.23503e-06),
    12: (0.0, -0.0103986, 0.000239313, 2.38336e-05, -3.69932e-06, 1.31519e-07),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (61.016, 0.72, 1.8208),  # 1
        (4.806, 1.93, None),
        (8.46, 1.22, 1.94595),
        (13.072, d4, None),
        (7.706, 1.64, 1.5924),  # 5
        (-7.637, 1.28, None),
        (-10.719, 0.76, 2.0816),
        (29.095, 1.08, None),
        (-453.821, 1.33, 1.5168),
        (-5.389, d10, None),  # 10
        (-35.792, 1.2, 1.5247),
        (15.795, d12, None),
        (INF, 0.64, 1.54892),
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453651B2/embodiment-12")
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
