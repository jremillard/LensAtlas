"""Zoom lens, 5 elements, 5.6 to 16 mm, f/2.69 to 4.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (15.17873, 6.46181, 2.06797),
    2: (6.04837, 9.21966, 2.067769),
    3: (0.72232, 13.81607, 2.067366),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7293, 0.000301792, 5.54304e-07, 1.26526e-07, -1.36967e-09),
    6: (-100.0, 0.00152083, 9.20001e-07, -2.74051e-06, -8.7885e-08),
    10: (-2.0035, -0.000498255, -1.32297e-05, 1.23281e-05, 8.52919e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (39.6857, 1.05, 1.85135),  # 1
        (5.0888, 1.6578, None),
        (7.9288, 1.65, 1.84666),
        (16.7722, d4, None),
        (4.8421, 1.8, 1.6935),  # 5
        (234.7727, 0.108, None),
        (34.6361, 1.7014, 1.84666),
        (5.2926, 0.5, None),
        (-301.0653, 1.0, 1.6935),
        (-7.7243, d10, None),  # 10
        (INF, 0.76, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542215B2/example-5")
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
