"""Zoom lens, 11 elements, 4.141 to 55.89 mm, f/1.44 to 1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 20.525, 7.5791, 1.5015, 3.50496),
    2: (15.415, 5.81, 3.6829, 5.3978, 3.501891),
    3: (18.717, 2.508, 6.1362, 2.9445, 3.498671),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.07743e-05, -1.75215e-07, -2.59908e-07, -2.65678e-08),
    11: (0.0, -0.000113492, -6.16718e-08, -5.11408e-09, 6.51619e-10),
    12: (0.0, 0.000330354, -1.21222e-07, 5.5682e-09, 6.59348e-10),
    15: (0.0, -3.38462e-05, 8.35196e-07, 3.13446e-08, -4.56078e-09),
    17: (0.0, 0.000150338, 2.63736e-06, -1.08798e-07, -4.4247e-09),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (39.354, 1.2, 1.84666),  # 1
        (22.208, 7.18, 1.60311),
        (1417.369, 0.2, None),
        (22.548, 4.88, 1.6779),
        (76.322, d5, None),  # 5
        (76.322, 0.8, 1.7725),
        (5.62, 3.22, None),
        (-8.885, 0.8, 1.66547),
        (7.056, 2.49, 1.78472),
        (-96.715, d10, None),  # 10
        (9.188, 4.92, 1.60602),
        (-11.671, 0.95, None),
        (-17.818, 0.8, 1.80518),
        (26.042, d14, None),
        (12.591, 0.8, 1.68906),  # 15
        (5.174, 3.93, 1.66547),
        (-22.97, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940221A/example-7")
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
