"""Telephoto lens, 9 elements, 194.9 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d10, d13
    1: (INF, 4.87, 27.9),
    2: (1223.5, 17.88, 14.89),
}


def rows(d10, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (112.693, 8.29, 1.48749),  # 1
        (INF, 0.2, None),
        (51.4, 11.49, 1.497),
        (168.593, 0.3, None),
        (43.195, 9.43, 1.497),  # 5
        (97.81, 1.11, None),
        (137.977, 2.5, 1.60342),
        (30.398, 22.44, None),
        (83.33, 3.69, 1.48749),
        (176.08, d10, None),  # 10
        (3421.511, 4.96, 1.7495),
        (-42.11, 2.0, 1.7),
        (42.11, d13, None),
        (-47.092, 2.0, 1.7725),
        (-60.35, 3.27, None),  # 15
        (89.0, 4.45, 1.51112),
        (-89.0, 67.555942, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5325234A/example-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
