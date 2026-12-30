"""Zoom lens, 12 elements, 28.978 to 135.27 mm, f/4.679 to 7.184. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d23
    1: (0.913, 19.409, 10.889, 41.133),
    2: (17.004, 9.096, 5.778, 58.997),
    3: (33.38, 1.088, 2.912, 73.225),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.8371e-07, 1.6169e-08, 6.8133e-10, -5.755e-13),
    22: (0.0, -3.6801e-05, -9.3799e-08, 4.3307e-10, -2.3714e-12),
}  # fmt: skip


def rows(d5, d12, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (142.216, 2.7, 1.80518),  # 1
        (60.186, 6.5, 1.48749),
        (-337.896, 0.2, None),
        (46.151, 4.65, 1.713),
        (138.514, d5, None),  # 5
        (101.25, 1.6, 1.7725),
        (14.925, 0.08, 1.5254),
        (15.139, 6.136, None),
        (-26.169, 1.6, 1.72916),
        (42.175, 0.2, None),  # 10
        (32.65, 2.9, 1.80809),
        (-126.198, d12, None),
        (INF, 1.0, None),
        (39.506, 2.8, 1.48749),
        (-65.213, 0.2, None),  # 15
        (32.094, 2.8, 1.48749),
        (-120.62, 3.038, None),
        (-34.953, 1.54, 1.84666),
        (-234.122, d19, None),
        (27.111, 5.2, 1.51633),  # 20
        (-33.298, 4.677, None),
        (-156.822, 1.7, 1.75512),
        (46.336, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-5")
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
