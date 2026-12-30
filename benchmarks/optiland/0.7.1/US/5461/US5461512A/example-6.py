"""Zoom lens, 7 elements, 30.63 to 86.59 mm, f/4.1 to 8.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d15
    1: (60.013, 10.17, 10.16),
    2: (26.042, 2.333, 30.24),
    3: (1.439, 1.11, 50.2),
}


def rows(d2, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-460.06, 3.0, 1.51872),  # 1
        (45.093, d2, None),
        (50.887, 14.42, 1.71616),
        (-206.036, 4.477, None),
        (19.6276, 8.159, 1.51872),  # 5
        (55.977, 4.294, None),
        (-48.5177, 2.4, 1.76167),
        (20.3558, 1.923, None),
        (29.1091, 3.596, 1.62286),
        (-29.1091, 2.551, None),  # 10
        (INF, d11, None),
        (-48.007, 3.982, 1.76167),
        (-19.1574, 1.605, None),
        (-15.7039, 3.0, 1.71616),
        (-67.5502, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5461512A/example-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg_1"] = focal_length(build(table[0:2]))
out["fg_2"] = focal_length(build(table[2:10]))
out["fg_3"] = focal_length(build(table[11:15]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
