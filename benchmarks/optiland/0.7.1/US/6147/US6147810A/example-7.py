"""Zoom lens, 16 elements, 28.9 to 193.24 mm, f/3.6 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d13, d14, d18, d21, d24, d30
    1: (1.0, 7.97, 11.39, 11.24, 0.8, 1.8, 11.46, 44.0655),
    2: (18.64, 10.57, 10.27, 1.38, 2.27, 6.06, 5.73, 63.32842),
    3: (42.21, 15.25, 1.13, 1.49, 2.42, 9.55, 2.09, 72.62388),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.78935e-06, -4.14745e-09, 8.35869e-12, 3.40595e-15),
    28: (0.0, 7.15437e-06, -1.89273e-11, 8.90354e-11, -2.7057e-13),
}  # fmt: skip


def rows(d5, d7, d13, d14, d18, d21, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (110.462, 1.5, 1.846658),  # 1
        (65.858, 9.62, 1.56907),
        (3801.583, 0.2, None),
        (57.45, 6.76, 1.712995),
        (153.053, d5, None),  # 5
        (98.252, 1.7, 1.696797),
        (20.065, d7, None),
        (-53.136, 1.1, 1.882997),
        (23.56, 0.52, None),
        (24.222, 4.12, 1.84666),  # 10
        (-48.645, 0.4, None),
        (-35.185, 1.0, 1.882997),
        (278.283, d13, None),
        (INF, d14, None),
        (INF, 0.39, None),  # 15
        (29.436, 1.0, 1.84666),
        (16.511, 5.42, 1.696797),
        (-45.131, d18, None),
        (27.883, 4.52, 1.48749),
        (-25.709, 1.0, 1.882997),  # 20
        (368.478, d21, None),
        (-33.741, 2.25, 1.84666),
        (-14.714, 1.0, 1.712995),
        (97.111, d24, None),
        (62.233, 6.63, 1.563839),  # 25
        (-25.157, 0.2, None),
        (-1590.68, 2.76, 1.48749),
        (-44.31, 3.13, None),
        (-21.158, 1.4, 1.846658),
        (-50.05, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6147810A/example-7")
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
