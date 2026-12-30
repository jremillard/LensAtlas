"""Television zoom lens with 30 times range and a moving corrector against distortion, 25 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 30
EPD = 0.83  # no value depends on it

POSITIONS = {  # d20, d22, d29, d30, d38, d52
    1: (6.0, 1.0, 163.696, 50.0, 7.5, 20.11313),
    2: (71.783, 26.0, 60.547, 41.149, 28.717, 20.16897),
    3: (131.944, 1.0, 14.639, 19.55, 61.064, 20.34702),
    4: (140.825, 1.0, 0.872, 2.725, 82.775, 20.70683),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -6.55424e-08, 2.730667e-11, -4.23002e-15),
}  # fmt: skip


def rows(d20, d22, d29, d30, d38, d52):
    """Surfaces 1 to 52: radius, thickness, index."""
    return [
        (2225.27, 5.0, 1.713),  # 1
        (131.3, 12.74, None),
        (245.15, 7.5, 1.80518),
        (411.66, 21.26, None),
        (-229.08, 5.0, 1.713),  # 5
        (1544.05, 0.75, None),
        (270.44, 8.0, 1.80518),
        (1097.59, 3.93, None),
        (454.71, 10.0, 1.62041),
        (-507.92, 0.2, None),  # 10
        (-3554.02, 4.2, 1.80518),
        (203.85, 0.62, None),
        (209.08, 22.0, 1.43386),
        (-227.27, 0.2, None),
        (574.25, 15.0, 1.43386),  # 15
        (-273.63, 0.2, None),
        (270.56, 10.5, 1.43386),
        (4899.63, 0.2, None),
        (151.47, 9.5, 1.62041),
        (334.52, d20, None),  # 20
        (INF, 2.0, 1.51633),
        (INF, d22, None),
        (136.4, 2.0, 1.713),
        (42.12, 10.5, None),
        (-96.98, 2.0, 1.734),  # 25
        (38.05, 9.5, 1.80518),
        (-622.59, 5.0, None),
        (-90.38, 2.0, 1.713),
        (358.25, d29, None),
        (INF, d30, None),  # 30
        (-356.55, 2.0, 1.74),
        (130.08, 15.0, 1.734),
        (-97.8, 0.2, None),
        (132.19, 15.5, 1.691),
        (-94.21, 2.0, 1.74),  # 35
        (7760.09, 0.2, None),
        (134.48, 8.0, 1.62041),
        (4380.76, d38, None),
        (-150.33, 2.0, 1.713),
        (64.9, 0.2, None),  # 40
        (44.23, 6.0, 1.80518),
        (146.86, 5.0, None),
        (-212.8, 2.0, 1.62041),
        (113.87, 50.0, None),
        (134.2, 2.0, 1.80518),  # 45
        (37.97, 1.5, None),
        (41.32, 10.0, 1.51742),
        (-105.1, 0.2, None),
        (154.39, 7.5, 1.51742),
        (-146.54, 0.0, None),  # 50
        (INF, 69.2, 1.51633),
        (INF, d52, None),  # 52
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4245891A/table-i")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
