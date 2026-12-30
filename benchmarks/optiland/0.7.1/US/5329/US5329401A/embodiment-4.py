"""Zoom lens, 13 elements, 18.399 to 27.3 mm, f/4.07 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d15, d22
    1: (20.808, 3.914, 5.867, 34.997882),
    2: (7.653, 6.449, 3.333, 39.219154),
    3: (2.694, 7.934, 1.847, 41.693886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.112e-06, -1.0463e-09, 2.6766e-13, 9.4821e-16),
}  # fmt: skip


def rows(d7, d12, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (90.937, 2.5, 1.79668),  # 1
        (31.382, 13.0, None),
        (-278.297, 1.5, 1.84042),
        (27.974, 4.0, 1.77279),
        (30.032, 8.01, None),  # 5
        (43.281, 4.7, 1.80458),
        (215.269, d7, None),
        (22.602, 1.5, 1.7552),
        (12.892, 5.0, 1.4645),
        (-42.867, 0.1, None),  # 10
        (27.354, 2.0, 1.5186),
        (41.149, d12, None),
        (-55.604, 1.5, 1.6968),
        (16.631, 2.0, 1.73038),
        (66.434, d15, None),  # 15
        (17.545, 3.0, 1.73038),
        (17.053, 3.0, None),
        (-27.216, 3.0, 1.6516),
        (-19.139, 0.1, None),
        (97.697, 9.0, 1.603),  # 20
        (-11.988, 1.5, 1.73038),
        (-33.438, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329401A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
