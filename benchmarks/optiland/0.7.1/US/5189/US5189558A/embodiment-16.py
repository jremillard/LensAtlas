"""Zoom lens, 9 elements, 6.7 to 50.44 mm, f/1.85 to 2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17
    1: (0.7, 17.193, 4.719, 5.356),
    2: (9.744, 8.149, 2.984, 7.091),
    3: (16.493, 1.4, 8.574, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00030923, -6.9943e-07, -2.4097e-07),
    16: (0.0, -0.00014135, -5.1072e-06, 1.218e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (38.955, 1.2, 1.84666),  # 1
        (22.9987, 4.25, 1.56873),
        (-279.6634, 0.15, None),
        (21.3776, 3.25, 1.60311),
        (94.2597, d5, None),  # 5
        (204.4263, 0.9, 1.6968),
        (7.7743, 2.8, None),
        (-12.6764, 0.8, 1.60311),
        (11.2751, 2.0, 1.84666),
        (68.6575, d10, None),  # 10
        (INF, 1.4, None),
        (6.52, 3.6, 1.6968),
        (173.1581, 0.15, None),
        (15.0584, 0.8, 1.84666),
        (5.6605, d15, None),  # 15
        (10.5785, 2.55, 1.58913),
        (-26.8865, d17, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, 1.16, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-16")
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
