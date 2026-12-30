"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (3.24, 9.0, 24.11, 8.106605),
    2: (19.24, 6.712, 10.676, 38.816322),
    3: (36.24, 1.137, 2.5, 74.552099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -9.3771e-07, 9.8042e-09, -1.5774e-10, 9.5526e-13, -2.1664e-15),
    5: (0.0, 1.6117e-05, -8.2379e-09, 4.7967e-10, -2.3226e-12, -2.7882e-15),
    8: (0.0, 2.8766e-05, 3.1932e-08, 2.3659e-09, -1.1119e-11, -3.0194e-14),
    15: (0.0, 1.0069e-05, 4.2316e-07, -1.6964e-08, 2.2839e-10, -4.6096e-14),
    17: (0.0, 6.1828e-06, -1.1148e-07, 3.4762e-09, -1.6648e-11, -4.2342e-15),
    18: (0.0, -1.5908e-05, -1.3729e-07, 1.7717e-09, 5.6731e-12, -9.101e-14),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (32.525, 2.5, 1.84666),  # 1
        (24.445, 0.5, None),
        (27.548, 4.803, 1.5168),
        (705.373, d4, None),
        (-53.635, 1.7, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.5, 1.78472),
        (79.869, d8, None),
        (INF, 11.0, 1.5168),
        (INF, 0.7, None),  # 10
        (INF, 0.5, None),
        (21.462, 1.735, 1.84666),
        (13.705, 0.3, None),
        (14.306, 4.7, 1.51728),
        (-21.883, 0.2, None),  # 15
        (INF, d16, None),
        (-93.734, 4.5, 1.84666),
        (-26.808, 3.5, None),
        (-14.422, 1.2, 1.744),
        (125.57, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6002526A/embodiment-7")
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
