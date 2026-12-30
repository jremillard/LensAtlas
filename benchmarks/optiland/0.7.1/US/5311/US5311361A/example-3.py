"""Zoom lens, 9 elements, 36.2 to 67.95 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d19
    1: (1.8, 18.6, 23.666388),
    2: (7.67, 9.92, 26.494961),
    3: (13.54, 1.39, 29.007652),
}


def rows(d4, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.839, 1.5, 1.80518),  # 1
        (20.726, 0.3, None),
        (21.241, 7.36, 1.6425),
        (89.788, d4, None),
        (313.943, 1.2, 1.72916),  # 5
        (18.196, 2.11, None),
        (35.08, 1.04, 1.7725),
        (17.681, 2.63, None),
        (18.483, 2.76, 1.76182),
        (35.364, d10, None),  # 10
        (INF, 1.0, None),
        (15.276, 3.35, 1.56873),
        (-23.56, 1.06, None),
        (-16.914, 1.0, 1.80518),
        (-37.483, 7.38, None),  # 15
        (-104.824, 2.42, 1.61484),
        (-20.923, 5.7, None),
        (-9.639, 1.17, 1.7725),
        (-18.946, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311361A/example-3")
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
