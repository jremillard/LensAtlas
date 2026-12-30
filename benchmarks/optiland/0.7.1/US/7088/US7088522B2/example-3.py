"""Zoom lens, 12 elements, 6.18 to 84.99 mm, f/2.89 to 3.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d12, d13, d20, d23, d25
    1: (0.8, 28.69, 9.6, 6.36, 2.3, 8.777891),
    2: (26.81, 8.24, 1.93, 6.1, 7.11, 8.77944),
    3: (35.03, 2.47, 1.419, 13.85, -0.99, 8.769135),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.884565, -7.69796e-05, 0.000102238, -5.8223e-05, 1.98882e-05, -3.81536e-06, 3.57873e-07, 0.0, -2.41046e-09),
}  # fmt: skip


def rows(d5, d12, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (62.442, 1.4, 1.84666),  # 1
        (38.194, 4.8, 1.43875),
        (-293.365, 0.2, None),
        (34.133, 2.96, 1.772499),
        (89.625, d5, None),  # 5
        (36.111, 0.9, 1.8061),
        (8.347, 5.3, None),
        (-22.065, 0.75, 1.518229),
        (29.872, 0.5, None),
        (16.281, 2.5, 1.92286),  # 10
        (117.153, 0.7, 1.698947),
        (26.862, d12, None),
        (INF, d13, None),
        (10.957, 2.7, 1.583126),
        (-147.576, 2.3, None),  # 15
        (15.075, 0.7, 1.84666),
        (8.975, 0.8, None),
        (30.045, 1.6, 1.48749),
        (93.659, 1.16, None),
        (INF, d20, None),  # 20
        (20.797, 2.4, 1.696797),
        (-18.374, 0.6, 1.84666),
        (-56.85, d23, None),
        (INF, 2.2, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7088522B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
