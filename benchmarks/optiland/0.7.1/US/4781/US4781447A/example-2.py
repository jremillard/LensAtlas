"""Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.7. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11, d13
    1: (11.483, 1.589, 7.505195),
    2: (5.793, 18.872, 7.50727),
    3: (1.644, 42.591, 7.530678),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.714, 2.37, 1.7859),  # 1
        (63.963, 0.89, None),
        (-44.24, 0.8, 1.72),
        (13.577, 4.53, None),
        (37.064, 0.75, 1.84666),  # 5
        (16.879, 2.83, 1.7725),
        (-22.914, d7, None),
        (-40.236, 3.4, 1.60342),
        (-16.606, 2.57, None),
        (-14.144, 1.33, 1.741),  # 10
        (209.258, d11, None),
        (228.227, 7.78, 1.491),
        (-46.913, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4781447A/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
