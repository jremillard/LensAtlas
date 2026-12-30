"""Zoom lens, 8 elements, 38.9 to 102.501 mm, f/4.32 to 7.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d15
    1: (2.0, 1.58525, 7.15929, 7.080424),
    2: (11.21359, 0.37, 3.94703, 19.137886),
    3: (16.74605, 2.01225, 1.5, 39.816985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.0435e-06, -4.9824e-08, 7.0504e-10, -7.3534e-12),
    9: (0.0, 0.0001402, -1.8453e-06, 1.2534e-07, -2.6473e-09),
    10: (0.0, 0.00018245, 1.4492e-06, -6.7267e-09, 1.1881e-10),
    14: (0.0, -1.1125e-05, 2.6278e-07, -5.7782e-09, 7.0254e-11),
}  # fmt: skip


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (14.492, 2.75, 1.48749),  # 1
        (474.3321, 1.0, 1.79952),
        (31.5033, d3, None),
        (-21.1491, 0.9138, 1.717),
        (-51.3952, 0.8666, None),  # 5
        (INF, d6, None),
        (12.729, 5.5579, 1.80518),
        (6.9185, 4.9171, 1.57099),
        (-19.8296, d9, None),
        (-11.0129, 1.0, 1.788),  # 10
        (-109.9254, 0.05, None),
        (-111.1094, 3.2, 1.84666),
        (-18.1871, 3.5, None),
        (-10.8935, 1.0, 1.788),
        (-26.0, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-20")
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
