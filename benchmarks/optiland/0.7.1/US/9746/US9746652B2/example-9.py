"""Projection zoom lens, 14 elements, 13 to 15.8 mm, f/2.56 to 3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.65  # no value depends on it

POSITIONS = {  # d9, d16, d18, d23, d30, d32
    1: (4.23, 6.09, 3.47, 0.81, 33.51, 0.08505673),
    2: (4.67, 3.22, 2.81, 1.3, 36.11, 0.05210193),
    3: (4.97, 1.18, 1.52, 1.75, 38.7, -0.03820789),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.7197e-05, -1.7942e-07, 2.66e-10, 2.7452e-14, -4.9556e-16, 4.4787e-19, -7.4039e-23),
    4: (0.0, 6.3092e-05, -9.257e-08, -1.2137e-10, 6.0835e-13, 9.5254e-16, -5.0351e-18, 4.6461e-21),
    29: (0.0, 3.5943e-06, 3.3927e-08, 1.4678e-09, -3.5727e-12, 0.0, 0.0, 0.0),
    30: (0.0, 1.9425e-05, 5.0128e-08, 6.5811e-10, 1.7683e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d16, d18, d23, d30, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (84.168, 2.3, 1.7725),  # 1
        (34.808, 9.0, None),
        (-30.286, 4.87, 1.53111),
        (-44.666, 7.18, None),
        (INF, 0.0, None),  # 5
        (INF, 47.0, 1.5168),
        (INF, 0.3, None),
        (2954.025, 2.0, 1.84666),
        (38.195, d9, None),
        (624.572, 6.42, 1.8061),  # 10
        (-28.587, 0.31, None),
        (-41.1, 1.5, 1.43875),
        (19.561, 5.41, None),
        (195.115, 7.46, 1.64769),
        (-16.305, 1.8, 1.7725),  # 15
        (811.486, d16, None),
        (34.101, 6.0, 1.72),
        (95.121, d18, None),
        (36.482, 3.35, 1.7432),
        (96.32, 8.34, None),  # 20
        (16.493, 5.3, 1.497),
        (-501.786, 0.3, None),
        (INF, d23, None),
        (82.18, 1.5, 1.834),
        (9.857, 5.47, 1.48749),  # 25
        (-166.384, 3.27, None),
        (-12.448, 1.6, 1.8),
        (-19.846, 0.3, None),
        (-192.595, 4.45, 1.48749),
        (-15.885, d30, None),  # 30
        (INF, 1.0, 1.5168),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746652B2/example-9")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
