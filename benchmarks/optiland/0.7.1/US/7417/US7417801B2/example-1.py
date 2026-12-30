"""Zoom lens, 11 elements, 5.87 to 58.51 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d18, d22, d24
    1: (0.7, 15.349, 4.514, 6.19, 1.042463),
    2: (9.66, 4.613, 12.961, 8.06, 1.051709),
    3: (21.061, 0.7, 21.317, 1.2, 1.09052),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 0.0014093928, 6.4270308e-05, -1.1160052e-06),
    18: (0.0, 0.0022759025, 9.1030103e-05, 1.0497633e-06),
    19: (0.0, -0.0003787771, 6.2957213e-05, -2.4910678e-06),
    20: (0.0, -0.000308036, 2.1335756e-05, -1.1483528e-06),
    22: (0.0, 0.00022689272, 1.2150381e-05, -4.4842741e-09),
}  # fmt: skip


def rows(d4, d10, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (23.251, 0.8, 1.84666),  # 1
        (14.228, 0.67, None),
        (14.872, 2.94, 1.7725),
        (193.405, d4, None),
        (21.828, 0.8, 1.883),  # 5
        (4.925, 2.67, None),
        (-15.711, 0.8, 1.883),
        (33.544, 0.1, None),
        (12.22, 1.6, 1.92286),
        (-702.237, d10, None),  # 10
        (INF, 1.0, None),
        (9.599, 1.47, 1.78472),
        (37.199, 0.1, None),
        (10.889, 1.8, 1.8042),
        (-10.0, 0.7, 1.84666),  # 15
        (11.144, 1.11, None),
        (26.135, 1.24, 1.53048),
        (1361.47, d18, None),
        (-8.592, 1.27, 1.6028),
        (-52.495, 0.1, None),  # 20
        (19.398, 2.71, 1.53048),
        (-9.439, d22, None),
        (INF, 1.36, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7417801B2/example-1")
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
