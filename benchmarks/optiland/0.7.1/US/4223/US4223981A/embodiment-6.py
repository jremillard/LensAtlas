"""Zoom lens, 13 elements, 80 to 200 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d23
    1: (1.367, 27.304, 20.568, 54.155794),
    2: (28.089, 17.304, 3.846, 54.116753),
    3: (44.989, 1.492, 2.758, 54.022367),
}


def rows(d5, d10, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (164.587, 1.8, 1.80518),  # 1
        (78.777, 5.0, 1.52),
        (-495.132, 0.1, None),
        (80.5, 4.5, 1.51118),
        (INF, d5, None),  # 5
        (-3000.0, 1.3, 1.713),
        (39.377, 5.7, None),
        (-46.793, 1.1, 1.58913),
        (47.803, 3.7, 1.80518),
        (858.884, d10, None),  # 10
        (-137.843, 3.0, 1.50137),
        (-78.921, 0.1, None),
        (103.905, 6.6, 1.52),
        (-51.174, 1.3, 1.75692),
        (-95.355, d15, None),  # 15
        (32.05, 7.73, 1.6583),
        (-6557.936, 5.15, None),
        (-151.186, 2.9, 1.74077),
        (77.279, 37.35, None),
        (-17.62, 1.45, 1.76684),  # 20
        (-32.0, 0.8, None),
        (500.0, 6.28, 1.54072),
        (-37.738, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4223981A/embodiment-6")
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
print(json.dumps(out))
