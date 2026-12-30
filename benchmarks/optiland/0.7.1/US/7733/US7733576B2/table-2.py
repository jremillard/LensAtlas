"""Zoom projection lens, 12 elements, 21.15 to 25.33 mm, f/2.38 to 2.67. Optiland 0.7.1.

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

POSITIONS = {  # d10, d24, d26
    1: (8.23, 33.0, 0.444487),
    2: (1.96, 37.66, 0.34741),
}


def rows(d10, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (74.336, 3.57, 1.7725),  # 1
        (831.593, 0.2, None),
        (39.814, 1.44, 1.8061),
        (14.811, 5.65, None),
        (-91.273, 1.26, 1.713),  # 5
        (25.635, 5.18, None),
        (31.826, 4.53, 1.80518),
        (-275.807, 0.58, None),
        (-77.639, 1.26, 1.7552),
        (1421.383, d10, None),  # 10
        (-748.693, 2.15, 1.7725),
        (-66.416, 0.2, None),
        (74.493, 2.15, 1.801),
        (-2736.302, 0.8, None),
        (45.232, 3.06, 1.56384),  # 15
        (-76.845, 0.39, None),
        (-45.186, 1.09, 1.84666),
        (-245.645, 12.49, None),
        (-79.877, 2.75, 1.80518),
        (39.608, 0.64, None),  # 20
        (208.768, 2.71, 1.713),
        (-33.037, 0.2, None),
        (57.598, 2.53, 1.6968),
        (-56.43, d24, None),
        (INF, 3.0, 1.48749),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7733576B2/table-2")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
