"""Zoom lens, 15 elements, 5.08 to 96.2 mm, f/3.1 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d20, d23, d25
    1: (0.6, 16.559, 4.694, 4.75, 2.532207),
    2: (11.747, 6.152, 8.342, 15.075, 2.530067),
    3: (22.737, 0.1, 10.12, 19.581, 2.519648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0192, -0.00012328129, -6.1500027e-06, 4.5743699e-07, -1.4914037e-08),
    19: (0.0, -0.0015593265, 5.0232743e-05, -1.1634268e-05, 5.1061706e-07),
    20: (0.0, -0.00034648925, 7.5190352e-05, -9.6402037e-06, 5.3028998e-07),
}  # fmt: skip


def rows(d5, d11, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (52.241, 0.8, 1.90366),  # 1
        (20.837, 3.695, 1.497),
        (14579.385, 0.1, None),
        (22.429, 2.802, 1.7725),
        (163.545, d5, None),  # 5
        (53.461, 0.6, 1.91082),
        (8.109, 3.623, None),
        (-8.308, 0.5, 1.883),
        (10.928, 0.01, 1.514),
        (10.928, 1.452, 1.94595),  # 10
        (-33.933, d11, None),
        (INF, 0.4, None),
        (6.352, 1.969, 1.76802),
        (31.977, 0.01, 1.514),
        (31.977, 0.5, 1.80518),  # 15
        (6.893, 0.01, 1.514),
        (6.893, 2.298, 1.65844),
        (14.35, 1.676, None),
        (53.489, 1.0, 1.53048),
        (-132.762, d20, None),  # 20
        (10.338, 2.318, 1.58913),
        (-30.041, 0.4, 1.8061),
        (27.344, d23, None),
        (INF, 0.6, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304303B2/example-5")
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
