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
    1: (0.4211, 14.1436, 13.90098),
    2: (9.7599, 9.3826, 13.90115),
    3: (15.5411, 0.5408, 13.90156),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 5.778e-06, -6.4871e-09),
    7: (0.0, -4.9441e-05, -1.9997e-07),
    14: (0.0, 7.237e-05, 6.9633e-08),
}  # fmt: skip


def rows(d4, d10, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (33.605, 7.0, 1.6516),  # 1
        (-37.417, 1.1, 1.80518),
        (-84.986, 0.2, 1.55),
        (-84.986, d4, None),
        (232.307, 0.95, 1.58913),  # 5
        (11.166, 0.2, 1.55),
        (11.166, 3.71, None),
        (-14.707, 0.95, 1.51633),
        (26.337, 2.55, 1.80518),
        (454.289, d10, None),  # 10
        (15.673, 6.4, 1.6779),
        (INF, 0.7, 1.7552),
        (33.906, 0.2, 1.55),
        (33.906, 2.1, None),
        (INF, 1.0, None),  # 15
        (22.363, 2.27, 1.7725),
        (-162.335, 0.2, None),
        (10.637, 2.4, 1.7725),
        (21.095, 1.03, None),
        (81.335, 1.0, 1.80518),  # 20
        (7.977, 3.2, None),
        (-11.541, 2.13, 1.7725),
        (-12.572, 0.2, None),
        (20.38, 1.8, 1.7725),
        (-46.017, 0.9, 1.80518),  # 25
        (-55.834, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4465342A/embodiment-4")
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
