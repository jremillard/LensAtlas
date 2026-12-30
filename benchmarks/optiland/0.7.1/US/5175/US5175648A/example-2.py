"""Zoom lens, 10 elements, 29.1 to 78.25 mm, f/3.24 to 7.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (9.87, 9.33, 9.97),
    2: (5.28, 4.78, 25.46),
    3: (0.6, 2.5, 47.03),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.689371, -4.5584e-06, -3.06883e-08),
    10: (-43.5404, 6.762e-05, 3.10836e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-40.971, 1.0, 1.8044),  # 1
        (28.739, 1.0, None),
        (24.739, 1.5, 1.583),
        (24.806, 1.2, None),
        (27.668, 4.0, 1.64769),  # 5
        (-850.013, d6, None),
        (17.423, 3.0, 1.65844),
        (214.353, 1.5, None),
        (-27.09, 1.2, 1.492),
        (-54.139, 0.6, None),  # 10
        (177.605, 1.2, 1.78472),
        (22.837, 6.0, 1.51633),
        (-16.001, d13, None),
        (62.802, 3.5, 1.60342),
        (-21.661, 0.5, None),  # 15
        (-29.531, 1.0, 1.7725),
        (1253.265, 4.5, None),
        (-13.368, 1.0, 1.7725),
        (249.36, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-2")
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
