"""Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (41.88, 1.1, 37.789049),
    2: (18.34, 7.83, 37.790965),
    3: (2.0, 16.61, 37.78827),
}


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (89.074, 2.0, 1.79952),  # 1
        (26.111, 8.17, None),
        (569.99, 1.9, 1.7725),
        (121.96, 0.1, None),
        (35.687, 4.73, 1.80518),  # 5
        (68.451, 0.2, 1.58921),
        (68.451, d7, None),
        (34.351, 3.87, 1.7725),
        (-405.893, 2.7, None),
        (26.06, 3.47, 1.7725),  # 10
        (120.217, 0.91, None),
        (-142.298, 7.0, 1.80518),
        (18.32, 4.78, None),
        (136.211, 2.84, 1.58144),
        (-34.654, d15, None),  # 15
        (207.252, 1.92, 1.6727),
        (-224.694, 0.0, None),
        (-224.694, 1.5, 1.6968),
        (95.103, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5035492A/example-6")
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
