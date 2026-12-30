"""Wide-angle zoom lens, 14 elements, 20 to 24 mm, f/4.03 to f/4.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d21, d27
    1: (8.29, 6.86, 2.25, 52.7),
    2: (5.38, 5.67, 2.99, 56.0),
    3: (3.12, 4.05, 3.64, 59.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.584245, -1.2309e-05, -6.36112e-09, -4.67542e-12, -1.93272e-14),
    27: (0.0, 1.30782e-05, 7.28518e-09, 3.33464e-11, -4.36057e-14),
}  # fmt: skip


def rows(d7, d13, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (57.6833, 3.2, 1.80518),  # 1
        (29.1332, 6.9, None),
        (50.8769, 3.5, 1.58313),
        (17.1175, 8.61, None),
        (72.9282, 7.7, 1.65412),  # 5
        (-49.4821, 1.8, 1.497),
        (20.1956, d7, None),
        (74.2238, 3.86, 1.78472),
        (-521.0662, 3.82, None),
        (-26.1461, 1.2, 1.60311),  # 10
        (2638.6837, 0.2, None),
        (29.2148, 5.74, 1.56732),
        (-36.5491, d13, None),
        (INF, 5.39, None),
        (-17.2845, 1.0, 1.83481),  # 15
        (-31.9588, 0.2, None),
        (22.8816, 3.15, 1.5927),
        (-57.0853, 0.2, None),
        (99.1739, 1.0, 1.834),
        (14.536, 7.2, 1.497),  # 20
        (-22.5145, d21, None),
        (-15.4333, 1.2, 1.834),
        (-113.4826, 0.15, None),
        (110.4077, 8.73, 1.497),
        (-21.2249, 0.15, None),  # 25
        (-145.8334, 5.0, 1.58313),
        (-36.6383, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715121B2/embodiment-5")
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
