"""Zoom lens, 8 elements, 5.97 to 16.86 mm, f/2.58 to 4.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (19.779, 3.698, 4.634, 1.000177),
    2: (7.964, 8.63, 4.767, 1.000346),
    3: (1.5, 18.336, 3.483, 1.000708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000365774, -6.98063e-06, 3.31239e-07, -2.10223e-08, 4.75955e-10, -1.53407e-12, -1.26119e-13, 1.38231e-15),
    8: (0.0, -8.29422e-05, -3.4954e-07, -4.2206e-08, 1.43521e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 8.62336e-05, 1.08403e-05, -1.14432e-06, 5.555e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.42708e-05, 3.15235e-06, -1.33726e-07, 2.51387e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (55.932, 1.2, 1.7725),  # 1
        (9.292, 1.61, None),
        (17.366, 1.2, 1.8061),
        (7.227, 2.86, None),
        (15.005, 2.68, 1.74077),  # 5
        (-2231.448, d6, None),
        (INF, 1.0, None),
        (9.417, 1.81, 1.7725),
        (44.394, 1.57, None),
        (15.037, 3.2, 1.84666),  # 10
        (5.0, 2.7, 1.5168),
        (11.073, 0.33, None),
        (32.514, 1.46, 1.6968),
        (-30.513, d14, None),
        (16.788, 1.85, 1.58913),  # 15
        (77.251, d16, None),
        (INF, 1.43, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995921B2/example-2")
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
