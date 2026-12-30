"""Projection lens, 13 elements, 1 to 1.2998 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d16, d18, d27
    1: (0.35253, 0.29249, 0.15139, 0.25161, -0.003451693),
    2: (0.21818, 0.23522, 0.28506, 0.30957, -0.003785583),
    3: (0.09516, 0.16985, 0.4503, 0.33272, -0.004168407),
}


def rows(d8, d13, d16, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (1.2446, 0.218, 1.5168),  # 1
        (32.2718, 0.00589, None),
        (4.3266, 0.08018, 1.70154),
        (0.6482, 0.23409, None),
        (-2.3634, 0.05475, 1.497),  # 5
        (0.8952, 0.11344, None),
        (1.04, 0.08605, 1.84666),
        (1.8296, d8, None),
        (19.5211, 0.08769, 1.7433),
        (-2.188, 0.00589, None),  # 10
        (1.6849, 0.0846, 1.713),
        (229.7953, 0.33244, None),
        (INF, d13, None),
        (-11.4184, 0.10357, 1.66672),
        (-0.5906, 0.04693, 1.84666),  # 15
        (-1.1471, d16, None),
        (1.155, 0.04693, 1.78472),
        (0.7215, d18, None),
        (-0.4696, 0.05475, 1.78472),
        (8.1848, 0.21733, 1.713),  # 20
        (-0.6579, 0.00587, None),
        (-19.4137, 0.08058, 1.62041),
        (-2.7318, 0.00587, None),
        (3.9431, 0.15105, 1.84666),
        (-1.9859, 0.47502, None),  # 25
        (INF, 0.92418, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6008952A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:8]))
out["fg2"] = focal_length(build(table[8:12]))
out["fg3"] = focal_length(build(table[13:16]))
out["fg5"] = focal_length(build(table[18:27]))
print(json.dumps(out))
