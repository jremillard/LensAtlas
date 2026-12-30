"""Zoom lens, 12 elements, 7.2 to 41.586 mm, f/1.64 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d21
    1: (1.0, 16.4, 4.435, 5.482, 2.0),
    2: (11.2, 6.2, 3.576, 6.341, 2.004015),
    3: (15.4, 2.0, 7.929, 1.988, 1.987003),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.7436, -4.58301e-05, 8.89371e-08, -5.39137e-09, 1.23221e-10),
    18: (4.00867, -7.82756e-05, 4.95936e-07, -2.91924e-08, 2.94816e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (46.16, 0.8, 1.80518),  # 1
        (20.559, 3.8, 1.51633),
        (-52.078, 0.2, None),
        (14.969, 2.0, 1.62299),
        (29.888, d5, None),  # 5
        (17.371, 0.65, 1.7725),
        (6.936, 2.5, None),
        (-9.693, 0.6, 1.6968),
        (9.693, 1.7, 1.84666),
        (-731.264, d10, None),  # 10
        (12.034, 1.8, 1.6968),
        (26.827, d12, None),
        (-2254.231, 1.8, 1.62299),
        (-17.613, 0.53, None),
        (23.171, 0.77, 1.84666),  # 15
        (8.105, 3.1, 1.6968),
        (-45.839, d17, None),
        (-50.0, 1.8, 1.492),
        (-42.434, 1.64, None),
        (INF, 4.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5202992A/embodiment-2")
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
print(json.dumps(out))
