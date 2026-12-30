"""Zoom lens, 6 elements, 35 to 70 mm, f/4.6 to 6.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (32.119, 36.49117),
    2: (14.747, 45.576642),
    3: (2.466, 58.422527),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.2177, -1.243e-06, 2.0857e-09, -1.9934e-11),
    6: (0.0, -2.2122e-06, -7.4253e-09, 2.4774e-10),
    11: (0.0, -0.00037379, -3.3626e-07, -4.7026e-09),
    12: (0.0, -0.00026163, 5.7877e-07, 3.5854e-09),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (240.681, 1.8, 1.8061),  # 1
        (21.536, 6.92, None),
        (31.216, 3.92, 1.80518),
        (65.55, d4, None),
        (INF, 1.0, None),  # 5
        (15.092, 6.07, 1.58313),
        (-24.326, 1.5, 1.74077),
        (-168.628, 5.68, None),
        (-53.269, 1.8, 1.72916),
        (-120.302, 4.56, None),  # 10
        (-113.674, 1.8, 1.49241),
        (88.971, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-11")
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
