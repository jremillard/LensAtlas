"""Zoom lens, 9 elements, 26 to 31 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (6.4, 36.784),
    2: (1.5341, 41.491),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (90.728, 3.4, 1.56873),  # 1
        (-2811.257, 0.1, None),
        (65.898, 1.5, 1.804),
        (15.89, 5.18, None),
        (73.486, 1.4, 1.804),  # 5
        (27.49, 6.84, None),
        (25.726, 2.4, 1.80518),
        (40.61, d8, None),
        (38.361, 8.55, 1.72342),
        (-77.574, 2.0, None),  # 10
        (22.047, 2.86, 1.804),
        (109.428, 1.53, None),
        (-48.177, 5.53, 1.84666),
        (20.603, 1.94, None),
        (-193.273, 2.41, 1.64),  # 15
        (-23.453, 0.1, None),
        (-5771.737, 2.1, 1.51821),
        (-33.615, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4185893A/example-ii")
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
