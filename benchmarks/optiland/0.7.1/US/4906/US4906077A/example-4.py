"""Zoom lens, 7 elements, 36 to 68 mm, f/3.6 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (11.78, 9.6),
    2: (6.839, 23.53),
    3: (3.476, 41.44),
}


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (18.266, 1.996, 1.6935),  # 1
        (24.406, 2.343, None),
        (-19.917, 7.6, 1.834),
        (-30.583, 2.715, None),
        (31.903, 4.198, 1.58267),  # 5
        (-9.876, 1.318, 1.80518),
        (-18.885, d7, None),
        (-44.034, 3.469, 1.80518),
        (-14.871, 1.056, None),
        (-14.69, 1.35, 1.834),  # 10
        (-38.401, 2.596, None),
        (-14.293, 1.4, 1.834),
        (-56.299, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906077A/example-4")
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
