"""Zoom lens, 6 elements, 3.333 to 6.5574 mm, f/2.8 to 3.4701. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d12, d16
    1: (0.95034, 5.86637, 5.00517, 0.5),
    2: (1.99811, 2.48455, 7.33922, 0.5),
    3: (0.96841, 0.85, 10.00347, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00058839, 6.1279e-07, -8.9392e-09, 2.5293e-09),
    4: (0.0, -0.0007867, 0.00012664, -8.0838e-06, 0.0),
    6: (0.0, 0.00026892, 0.00010456, -6.2492e-06, 0.0),
    8: (0.0, -0.0002688, 1.3308e-05, -1.5466e-07, 0.0),
    10: (0.0, 0.0016666, 3.0893e-05, 3.5494e-06, 0.0),
    12: (0.0, -0.00014223, 3.5655e-06, -3.0753e-08, 0.0),
}  # fmt: skip


def rows(d3, d6, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-8.48, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, d3, None),
        (-6.24, 0.7, 1.4875),
        (4.48, 1.22, 1.7552),  # 5
        (12.64, d6, None),
        (INF, 0.0, None),
        (5.46, 5.43, 1.6385),
        (-4.32, 0.7, 1.7552),
        (-133.95, 1.66, None),  # 10
        (8.88, 1.72, 1.4875),
        (-10.25, d12, None),
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-5")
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
