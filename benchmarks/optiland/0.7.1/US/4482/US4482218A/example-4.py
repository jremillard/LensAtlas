"""Zoom lens, 14 elements, 14.036 to 66.672 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d14, d28
    1: (1.495, 19.951, 7.298, 15.619),
    2: (13.8309, 14.5023, 0.4108, 15.619),
    3: (20.0881, 1.3743, 7.2816, 15.619),
}


def rows(d5, d10, d14, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (84.146, 2.0, 1.80518),  # 1
        (35.583, 7.87, 1.58913),
        (-103.996, 0.1, None),
        (27.917, 4.07, 1.58913),
        (95.165, d5, None),  # 5
        (363.049, 0.9, 1.6935),
        (12.195, 2.61, None),
        (-16.671, 0.9, 1.6935),
        (13.785, 2.79, 1.80518),
        (-7680.848, d10, None),  # 10
        (39.088, 0.9, 1.64769),
        (17.07, 0.54, None),
        (18.367, 3.78, 1.51633),
        (-30.864, d14, None),
        (INF, 7.5, 1.51633),  # 15
        (INF, 2.0, None),
        (INF, 1.68, None),
        (20.31, 2.44, 1.62041),
        (114.173, 6.0, None),
        (INF, 4.22, None),  # 20
        (-127.783, 4.2, 1.84666),
        (16.023, 6.76, None),
        (58.319, 2.41, 1.60311),
        (-30.084, 0.5, None),
        (21.765, 2.73, 1.55963),  # 25
        (-99.914, 2.0, None),
        (INF, 6.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4482218A/example-4")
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
