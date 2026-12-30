"""Projection zoom lens, 12 elements, 13.1 to 15.8 mm, f/2.56 to 3.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d9, d13, d15, d20, d27, d29
    1: (2.36, 3.71, 3.62, 0.87, 32.0, 1.025442),
    2: (2.37, 2.1, 2.58, 1.16, 34.34, 1.134397),
    3: (2.7, 0.97, 0.8, 1.42, 36.67, 1.326513),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 8.3734e-05, -2.0112e-07, 2.5696e-10, 4.2186e-14, -4.7473e-16, 4.5023e-19, -1.1939e-22),
    4: (0.0, 8.5222e-05, -1.4552e-07, -7.15e-11, 6.2871e-13, 8.944e-16, -5.1031e-18, 4.752e-21),
    26: (0.0, 4.1993e-06, -6.687e-08, 1.6644e-09, -1.1364e-11, 0.0, 0.0, 0.0),
    27: (0.0, 1.9827e-05, -1.0811e-07, 2.2224e-09, -1.5761e-11, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d13, d15, d20, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (71.654, 2.3, 1.804),  # 1
        (33.371, 9.0, None),
        (-66.811, 4.0, 1.53111),
        (157.587, 13.63, None),
        (INF, 0.0, None),  # 5
        (INF, 43.0, 1.5168),
        (INF, 0.48, None),
        (140.647, 3.32, 1.84666),
        (-139.753, d9, None),
        (-77.51, 1.6, 1.43875),  # 10
        (17.613, 7.38, None),
        (421.247, 5.62, 1.78125),
        (64.368, d13, None),
        (30.382, 6.0, 1.72),
        (126.529, d15, None),  # 15
        (36.148, 2.87, 1.697),
        (87.275, 0.4, None),
        (15.197, 5.16, 1.497),
        (-206.418, 0.3, None),
        (INF, d20, None),  # 20
        (94.491, 1.6, 1.834),
        (9.395, 4.99, 1.48749),
        (930.351, 3.25, None),
        (-11.887, 2.34, 1.8),
        (-15.483, 0.63, None),  # 25
        (89.41, 3.75, 1.48749),
        (-25.352, d27, None),
        (INF, 1.0, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746652B2/example-11")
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
