"""Zoom lens, 16 elements, 28.25 to 131.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d22, d28
    1: (2.5, 21.0, 3.5, 2.0, 10.0, 42.005275),
    2: (20.0, 10.57, 1.88, 7.96, 5.66, 52.435981),
    3: (37.5, 2.06, 1.05, 13.17, 1.29, 60.936027),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (0.0, 2.64937e-06, 7.58889e-09, -3.57526e-11, 6.6623e-14),
}  # fmt: skip


def rows(d5, d13, d16, d19, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (178.667, 2.5, 1.84666),  # 1
        (66.799, 7.9, 1.6968),
        (-1252.647, 0.2, None),
        (57.131, 4.9, 1.713),
        (161.523, d5, None),  # 5
        (107.659, 1.2, 1.83481),
        (17.598, 6.0, None),
        (-81.764, 1.1, 1.804),
        (51.646, 0.2, None),
        (29.19, 5.2, 1.84666),  # 10
        (-47.175, 0.5, None),
        (-37.76, 1.1, 1.83481),
        (83.1, d13, None),
        (28.965, 1.0, 1.834),
        (17.428, 3.4, 1.60311),  # 15
        (-171.007, d16, None),
        (34.368, 3.3, 1.51742),
        (-33.746, 1.0, 1.76182),
        (-122.933, d19, None),
        (-34.287, 1.0, 1.713),  # 20
        (76.823, 2.0, 1.84666),
        (200.236, d22, None),
        (92.111, 6.7, 1.6968),
        (-26.395, 0.2, None),
        (74.996, 2.8, 1.60311),  # 25
        (1649.375, 4.8, None),
        (-21.97, 2.0, 1.84666),
        (-47.032, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061180A/example-5")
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
