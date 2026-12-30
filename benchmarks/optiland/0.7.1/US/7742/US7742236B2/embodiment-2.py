"""Zoom lens, 6 elements, 6.35 to 19.14 mm, f/2.86 to 5.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (19.245, 4.26, 2.922),
    2: (6.555, 10.294, 2.309),
    3: (1.681, 15.738, 2.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.42621e-05, -1.55689e-06, -1.75209e-08, -5.96159e-09),
    4: (0.0, -0.000237013, 9.96187e-07, -2.90732e-07, -2.39427e-10),
    9: (0.0, -0.00352901, -0.000541464, 6.74261e-05, -4.9487e-06),
    10: (0.0, -0.000667733, -0.000367845, 6.78896e-05, -3.17563e-06),
    11: (0.0, 0.000798351, -6.52446e-05, 5.47636e-06, -1.66487e-07),
    12: (0.0, 0.00146386, -7.31221e-05, 5.57682e-06, -1.71755e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 0.6, 1.618),  # 1
        (7.9837, 2.114, None),
        (12.533, 1.7, 1.583),
        (25.5333, d4, None),
        (INF, -0.3, None),  # 5
        (5.4098, 2.8, 1.835),
        (-7.1239, 0.591, 1.72825),
        (6.2129, 0.6, None),
        (7.7755, 0.88, 1.5247),
        (6.8027, d10, None),  # 10
        (-530.4451, 1.65, 1.5247),
        (-9.328, d12, None),
        (INF, 0.4, 1.45847),
        (INF, 1.0, None),
        (INF, 0.5, 1.56882),  # 15
        (INF, 0.6, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7742236B2/embodiment-2")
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
