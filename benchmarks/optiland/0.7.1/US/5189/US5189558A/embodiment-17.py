"""Zoom lens, 10 elements, 6.7 to 50.44 mm, f/1.85 to 2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19
    1: (0.7, 15.571, 5.966, 3.459),
    2: (9.559, 6.713, 3.317, 6.108),
    3: (15.671, 0.6, 7.925, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.000182, -2.3816e-06, 1.5287e-08),
    18: (0.0, -4.5037e-05, -8.2357e-06, 2.4085e-07),
}  # fmt: skip


def rows(d5, d10, d17, d19):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (26.3774, 1.2, 1.84666),  # 1
        (17.7731, 4.9, 1.56873),
        (657.199, 0.15, None),
        (22.1232, 2.9, 1.60311),
        (71.7507, d5, None),  # 5
        (100.2516, 0.9, 1.834),
        (6.6206, 2.5, None),
        (-8.8402, 0.8, 1.6223),
        (9.865, 2.4, 1.84666),
        (-51.6671, d10, None),  # 10
        (14.295, 2.2, 1.58913),
        (-43.2848, 0.6, None),
        (INF, 1.4, None),
        (10.4076, 3.0, 1.62374),
        (-24.0926, 0.15, None),  # 15
        (71.1257, 0.8, 1.84666),
        (7.0558, d17, None),
        (10.586, 2.2, 1.58913),
        (-52.7672, d19, None),
        (INF, 1.6, 1.51633),  # 20
        (INF, 4.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.6, 1.48749),
        (INF, 1.16, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-17")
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
