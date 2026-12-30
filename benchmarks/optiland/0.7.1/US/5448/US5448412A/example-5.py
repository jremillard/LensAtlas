"""Zoom lens, 15 elements, 100 to 400 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13, d16, d24
    1: (2.12, 56.7, 18.77, 73.228559),
    2: (49.47, 2.93, 25.19, 73.248882),
}


def rows(d8, d13, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (111.08, 9.0, 1.497),  # 1
        (958.2, 0.8, None),
        (48.825, 6.86, 1.48749),
        (57.041, 3.2, 1.7552),
        (44.602, 20.77, None),  # 5
        (90.766, 10.2, 1.48749),
        (-164.417, 3.3, 1.72047),
        (-578.755, d8, None),
        (-286.64, 1.8, 1.7725),
        (60.883, 3.8, None),  # 10
        (-69.086, 2.0, 1.755),
        (32.632, 4.3, 1.84666),
        (170.112, d13, None),
        (106.87, 5.8, 1.48749),
        (-38.112, 2.2, 1.8061),  # 15
        (-63.106, d16, None),
        (43.544, 4.7, 1.48749),
        (-278.882, 2.2, 1.76182),
        (349.224, 47.1, None),
        (63.953, 3.3, 1.56732),  # 20
        (-311.082, 2.69, None),
        (-42.664, 1.9, 1.7725),
        (48.917, 4.9, 1.58144),
        (-110.707, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448412A/example-5")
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
