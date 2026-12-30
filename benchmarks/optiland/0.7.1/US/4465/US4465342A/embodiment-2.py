"""Zoom lens, 16 elements, 14 to 42 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d4, d10, d26
    1: (0.3756, 13.8926, 15.00993),
    2: (9.7145, 9.1316, 15.00988),
    3: (15.4956, 0.2897, 15.00995),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 5.7262e-06, -6.315e-09),
    7: (0.0, -4.3571e-05, -5.3616e-08),
    14: (0.0, 8.2942e-05, 1.2728e-07),
}  # fmt: skip


def rows(d4, d10, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (34.537, 7.0, 1.6516),  # 1
        (-35.083, 1.1, 1.80518),
        (-78.118, 0.2, 1.55),
        (-78.118, d4, None),
        (86.978, 0.95, 1.58913),  # 5
        (11.027, 0.2, 1.55),
        (11.027, 3.71, None),
        (-15.006, 0.95, 1.60311),
        (22.17, 2.55, 1.80518),
        (-639.084, d10, None),  # 10
        (15.316, 6.4, 1.6779),
        (INF, 0.7, 1.7552),
        (35.412, 0.2, 1.55),
        (35.412, 2.1, None),
        (INF, 1.0, None),  # 15
        (22.245, 2.06, 1.7725),
        (272.449, 0.2, None),
        (12.239, 2.45, 1.7725),
        (44.295, 0.58, None),
        (56.207, 1.0, 1.80518),  # 20
        (7.896, 3.75, None),
        (-9.611, 2.13, 1.7725),
        (-11.774, 0.2, None),
        (20.943, 2.13, 1.7725),
        (-30.546, 0.9, 1.80518),  # 25
        (-37.331, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4465342A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:4], first=1))
out["fg2"] = focal_length(build(table[4:10], first=5))
out["fg3"] = focal_length(build(table[10:26], first=11))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
