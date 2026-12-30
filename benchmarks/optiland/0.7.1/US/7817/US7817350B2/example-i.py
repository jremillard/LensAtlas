"""Zoom lens, 6 elements, 4.76 to 16.76 mm, f/3.33 to 5.86. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12
    1: (15.78, 2.78, 5.811864),
    2: (6.63, 8.38, 5.384191),
    3: (0.6, 17.88, 5.836924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.720987, -0.000388747, 7.58009e-06, -8.06162e-07, 3.16173e-08, -3.99973e-10),
    3: (-0.566975, -5.56062e-05, 2.02631e-06, -4.35377e-07, 2.01018e-08, -2.67211e-10),
    6: (-0.563503, 0.000175494, 4.60266e-05, -3.29099e-06, -5.57532e-07, 1.26177e-07),
    9: (0.0, -0.000528657, 3.31108e-05, -0.000113103, 4.23084e-05, -5.54498e-06),
    11: (0.0, 0.000318445, -1.71912e-05, -1.86734e-06, 1.15958e-07, -2.13155e-09),
    12: (0.0, 0.000863194, -6.45017e-05, 1.03865e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (314.449, 1.1, 1.8047),  # 1
        (5.283, 1.671, None),
        (9.276, 1.972, 1.9972),
        (22.774, d4, None),
        (INF, 0.0, None),  # 5
        (4.44, 2.272, 1.8047),
        (-7.938, 0.4, 1.7552),
        (3.865, 0.721, None),
        (13.259, 1.012, 1.52996),
        (-20.207, d10, None),  # 10
        (18.741, 1.693, 1.66547),
        (-29.692, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817350B2/example-i")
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
