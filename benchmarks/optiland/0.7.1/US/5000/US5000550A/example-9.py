"""Zoom lens, 13 elements, 68 to 36 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d18, d24
    1: (0.95, 15.77, 3.31, 61.358428),
    2: (13.6, 9.45, 9.63, 56.085423),
    3: (38.35, 3.13, 15.95, 50.801671),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.9e-07, -1.37e-09, 3.33e-12, -2.68e-15),
}  # fmt: skip


def rows(d7, d14, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (148.925, 2.2, 1.7725),  # 1
        (39.437, 5.06, None),
        (161.711, 1.77, 1.68893),
        (207.985, 11.03, None),
        (-161.921, 1.8, 1.883),  # 5
        (66.611, 3.86, 1.84666),
        (-1691.055, d7, None),
        (112.777, 1.5, 1.84666),
        (35.015, 6.53, 1.71299),
        (-280.715, 0.15, None),  # 10
        (51.522, 4.69, 1.804),
        (1994.281, 0.15, None),
        (55.337, 3.37, 1.6968),
        (221.748, d14, None),
        (-152.245, 3.89, 1.78472),  # 15
        (-33.078, 1.19, 1.6968),
        (52.916, 2.67, None),
        (INF, d18, None),
        (-65.477, 1.72, 1.84666),
        (54.8, 2.14, None),  # 20
        (3663.553, 3.14, 1.6968),
        (-45.021, 0.15, None),
        (80.834, 4.31, 1.71299),
        (-74.396, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000550A/example-9")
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
