"""Zoom lens, 10 elements, 82 to 196 mm, f/4.62 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d14, d17
    1: (2.8064, 2.981, 24.5298, 23.3891, 40.60113),
    2: (24.7099, 0.5461, 14.9373, 13.513, 62.50322),
    3: (39.955, 7.4257, 2.7893, 3.5363, 77.74795),
}


def rows(d4, d7, d9, d14, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (53.993, 2.2, 1.80458),  # 1
        (37.137, 0.5, None),
        (37.749, 7.0, 1.5168),
        (-228.729, d4, None),
        (-42.349, 1.5, 1.66755),  # 5
        (32.372, 3.0, 1.7552),
        (-105.299, d7, None),
        (-300.511, 2.0, 1.78797),
        (68.734, d9, None),
        (474.746, 3.0, 1.58267),  # 10
        (-35.274, 0.5, None),
        (45.251, 4.5, 1.56384),
        (-32.297, 1.7, 1.80458),
        (-242.346, d14, None),
        (INF, 4.0, 1.7847),  # 15
        (-24.282, 1.5, 1.67163),
        (28.801, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5502594A/embodiment-2")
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
