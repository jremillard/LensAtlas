"""Zoom lens, 11 elements, 28.2704 to 85.3776 mm, f/3.3 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16, d22
    1: (1.8838, 3.1102, 1.2558, 6.7029, 7.7417),
    2: (6.3577, 2.5346, 1.8314, 3.0019, 22.7359),
    3: (8.6719, 1.2558, 3.1102, 1.2558, 43.6537),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.0, -0.000125, -5.128e-07, 3.764e-09, -1.856e-10),
}  # fmt: skip


def rows(d4, d10, d12, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (34.5991, 1.256, 1.80518),  # 1
        (19.2911, 1.256, None),
        (15.7512, 5.023, 1.62041),
        (79.9184, d4, None),
        (-119.9705, 1.256, 1.713),  # 5
        (12.3679, 0.65, None),
        (12.9708, 2.594, 1.80518),
        (47.6524, 1.514, None),
        (-25.3109, 1.256, 1.79668),
        (91.0879, d10, None),  # 10
        (25.6795, 1.758, 1.58913),
        (-27.079, d12, None),
        (INF, 1.884, None),
        (53.9015, 3.516, 1.5186),
        (-7.0331, 1.507, 1.80518),  # 15
        (-10.4195, d16, None),
        (-24.4187, 2.637, 1.80518),
        (-13.2691, 0.126, None),
        (-19.3608, 1.256, 1.84042),
        (-55.4415, 4.096, None),  # 20
        (-9.4419, 1.507, 1.713),
        (-57.7526, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-27")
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
