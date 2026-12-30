"""Zoom lens, 13 elements, 29 to 40 mm, f/4.1 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13, d16, d22, d24
    1: (46.2, 3.15, 12.49, 1.0, 38.831148),
    2: (28.96, 5.59, 10.05, 7.47, 38.825407),
}


def rows(d8, d13, d16, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (255.632, 2.91, 1.7859),  # 1
        (-1033.458, 0.1, None),
        (99.052, 1.4, 1.7725),
        (21.843, 8.7, None),
        (-576.263, 1.2, 1.7725),  # 5
        (43.799, 0.1, None),
        (33.096, 4.52, 1.84666),
        (96.657, d8, None),
        (91.301, 4.17, 1.618),
        (-44.445, 0.1, None),  # 10
        (22.373, 6.81, 1.62041),
        (-41.386, 1.1, 1.76182),
        (39.226, d13, None),
        (-113.807, 3.94, 1.76182),
        (-15.667, 1.0, 1.7859),  # 15
        (49.16, d16, None),
        (166.398, 4.94, 1.48749),
        (-25.207, 0.1, None),
        (64.127, 4.78, 1.51454),
        (-39.296, 1.36, None),  # 20
        (-24.971, 1.2, 1.7859),
        (-103.035, d22, None),
        (-500.0, 1.5, 1.71736),
        (211.943, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5264965A/embodiment-2")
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
print(json.dumps(out))
