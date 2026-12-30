"""Zoom lens, 13 elements, 7.2 to 41.12 mm, f/1.84 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d14, d19, d23
    1: (0.7, 17.2, 4.84, 4.41, 2.05),
    2: (8.97, 8.93, 3.39, 5.86, 2.071023),
    3: (15.47, 2.43, 7.34, 1.91, 1.956044),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (8.2075, 0.00020181, 1.0027e-06, 0.0),
    21: (-0.49388, 0.00013384, -2.5956e-06, -4.8691e-09),
}  # fmt: skip


def rows(d5, d10, d14, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (63.888, 0.8, 1.80518),  # 1
        (23.09, 3.9, 1.58913),
        (-59.729, 0.2, None),
        (17.243, 2.6, 1.62299),
        (37.681, d5, None),  # 5
        (21.287, 0.65, 1.713),
        (7.613, 2.5, None),
        (-10.358, 0.6, 1.6968),
        (10.065, 1.7, 1.84666),
        (133.379, d10, None),  # 10
        (10.049, 2.2, 1.6968),
        (17.081, 0.5, None),
        (21.7, 1.6, 1.492),
        (22.813, d14, None),
        (30.13, 1.8, 1.7725),  # 15
        (-35.941, 0.2, None),
        (25.325, 0.8, 1.84666),
        (7.607, 3.4, 1.713),
        (-134.57, d19, None),
        (-7.136, 1.8, 1.492),  # 20
        (-6.403, 1.7, None),
        (INF, 4.9, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5202992A/embodiment-12")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
