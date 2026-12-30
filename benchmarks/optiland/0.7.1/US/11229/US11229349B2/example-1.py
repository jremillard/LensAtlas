"""Zoom lens, 9 elements, 41.201 to 77.639 mm, f/11.445 to 21.566. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16
    1: (2.402, 25.167, 19.683),
    2: (8.706, 27.134, 11.413),
    3: (12.209, 32.435, 2.608),
}


def rows(d5, d11, d16):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 6.852, None),  # 1
        (INF, 0.9, 1.5233),
        (INF, 0.2, None),
        (23.438, 2.574, 1.497),
        (-34.98, d5, None),  # 5
        (-15.067, 0.7, 2.0006),
        (31.443, 1.338, None),
        (-17.999, 1.0, 1.834),
        (-38.288, 0.2, None),
        (139.047, 3.726, 1.8467),  # 10
        (-16.084, d11, None),
        (147.451, 6.393, 1.497),
        (-31.032, 0.2, None),
        (43.037, 8.056, 1.497),
        (-29.313, 1.5, 1.8467),  # 15
        (-64.148, d16, None),
        (-33.34, 3.116, 1.8467),
        (-19.864, 1.5, 1.7725),
        (127.889, 11.373, None),
        (INF, 4.2, 1.5168),  # 20
        (INF, 1.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11229349B2/example-1")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
