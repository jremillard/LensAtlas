"""Zoom lens, 10 elements, 4.43 to 20.408 mm, f/3.21 to 5.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21
    1: (1.2, 9.461, 5.981, 6.838, 0.8004823),
    2: (7.425, 3.555, 3.181, 9.635, 0.7995899),
    3: (15.244, 1.2, 1.0, 11.812, 0.7999889),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000385002, -1.1078e-05, 2.35785e-07, -2.3416e-09),
    11: (0.0, -8.8732e-05, -1.27509e-05, 3.86587e-07, -1.51651e-08),
    13: (0.0, -0.000186002, 6.08479e-06, -3.29644e-07, 7.59412e-09),
    19: (0.0, 0.000953034, 1.41904e-05, 5.62952e-07, -2.39245e-08),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (41.161, 0.9, 1.84666),  # 1
        (19.891, 2.78, 1.62299),
        (84.365, 0.1, None),
        (22.692, 2.13, 1.835),
        (72.957, d5, None),  # 5
        (-188.206, 0.85, 1.835),
        (4.63, 2.01, None),
        (-95.437, 0.7, 1.7725),
        (11.017, 0.53, None),
        (10.46, 1.85, 1.80518),  # 10
        (-48.637, d11, None),
        (INF, d12, None),
        (9.091, 1.8, 1.58913),
        (156.328, 0.1, None),
        (7.238, 3.19, 1.48749),  # 15
        (18.307, 0.96, 1.84666),
        (5.402, 0.21, None),
        (6.11, 2.93, 1.48749),
        (-14.21, d19, None),
        (INF, 0.9, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7095564B2/embodiment-3")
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
