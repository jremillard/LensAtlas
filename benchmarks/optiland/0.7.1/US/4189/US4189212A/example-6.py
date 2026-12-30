"""Zoom lens, 13 elements, 25 to 47.766 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d9, d23
    1: (35.02, 38.879299),
    2: (15.341, 47.492031),
    3: (0.861, 59.625126),
}


def rows(d9, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (74.96, 3.7, 1.76684),  # 1
        (31.585, 9.3, None),
        (-1100.0, 4.8, 1.50137),
        (-67.23, 0.1, None),
        (-190.332, 2.1, 1.80985),  # 5
        (-89.0, 1.0, 1.76684),
        (36.661, 18.5, None),
        (56.6, 3.5, 1.74),
        (113.765, d9, None),
        (56.0, 3.5, 1.53172),  # 10
        (-121.0, 1.5, 1.80518),
        (-275.395, 0.1, None),
        (31.2, 3.9, 1.50137),
        (220.0, 0.1, None),
        (21.365, 6.7, 1.50137),  # 15
        (79.163, 3.75, None),
        (-554.0, 2.4, 1.80518),
        (16.7, 1.9, None),
        (350.0, 1.1, 1.6968),
        (87.133, 2.5, 1.50137),  # 20
        (-54.953, 0.1, None),
        (167.188, 2.1, 1.59551),
        (-62.039, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4189212A/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
