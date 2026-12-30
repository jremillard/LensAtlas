"""Zoom lens, 12 elements, 6.75 to 77.6 mm, f/2.6 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d26
    1: (2.0738, 23.72235, 8.3891, 2.95227, 1.479688),
    2: (16.32382, 8.13082, 3.70034, 17.69181, 1.48005),
    3: (25.17225, 1.27118, 2.18059, 29.46637, 1.480666),
}

ASPHERES = {  # surface: K, A6, A8
    17: (-1.2398, -1.2277e-07, -9.868e-10),
}  # fmt: skip


def rows(d5, d10, d15, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (58.0075, 1.2, 1.805182),  # 1
        (34.1633, 3.5, 1.603001),
        (-428.1467, 0.1, None),
        (33.854, 2.5, 1.49782),
        (142.0901, d5, None),  # 5
        (495.832, 1.0, 1.882997),
        (10.0959, 2.8, None),
        (-14.837, 1.0, 1.58913),
        (12.2952, 2.3, 1.808095),
        (-249.3612, d10, None),  # 10
        (INF, 0.5, None),
        (13.7682, 2.3, 1.49782),
        (-30.3672, 1.3184, None),
        (-12.2059, 1.0, 1.84666),
        (-20.6505, d15, None),  # 15
        (124.0192, 2.2, 1.80432),
        (-16.4504, 0.1, None),
        (8.1826, 3.6, 1.49782),
        (-18.9275, 1.1, 1.882997),
        (8.8897, d20, None),  # 20
        (16.0881, 1.7, 1.49782),
        (126.975, 5.55855, None),
        (INF, 1.6, 1.54437),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7251081B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
