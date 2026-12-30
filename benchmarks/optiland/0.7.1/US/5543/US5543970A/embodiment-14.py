"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.21 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16
    1: (29.59, 1.4, 5.2, 5.0, 13.208986),
    2: (14.168, 16.822, 2.376, 7.824, 13.207266),
    3: (2.0, 28.99, 4.956, 5.244, 13.207002),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00010644, -4.4401e-07, -1.1411e-08),
    11: (0.0, 2.3136e-05, 3.1636e-08, -5.765e-10),
    14: (0.0, 7.1539e-07, -2.0593e-08, -4.4352e-10),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (29.017, 1.5, 1.84666),  # 1
        (19.813, 1.4, None),
        (21.114, 5.1, 1.713),
        (345.71, d4, None),
        (-90.577, 1.2, 1.7725),  # 5
        (8.401, 3.7, None),
        (55.633, 1.9, 1.84666),
        (-138.775, d8, None),
        (INF, d9, None),
        (55.351, 3.0, 1.713),  # 10
        (-46.597, 6.7, None),
        (98.701, 6.3, 1.618),
        (-10.393, 1.3, 1.84666),
        (-17.8, d14, None),
        (INF, 5.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-14")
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
