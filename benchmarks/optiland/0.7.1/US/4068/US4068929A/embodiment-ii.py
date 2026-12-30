"""Telephoto lens, 7 elements, 293.9 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d10, d13
    1: (INF, 70.24, 1.25, 104.410218),
    2: (5739.76, 67.63, 3.86, 104.381269),
}


def rows(d6, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (102.802, 25.54, 1.43387),  # 1
        (-176.087, 13.92, None),
        (-139.762, 6.06, 1.7859),
        (2509.67, 10.11, None),
        (159.176, 15.7, 1.48749),  # 5
        (-995.393, d6, None),
        (43.254, 5.5, 1.7),
        (-149.054, 1.0, None),
        (-128.438, 1.0, 1.72151),
        (122.084, d10, None),  # 10
        (191.375, 4.5, 1.72151),
        (-51.161, 1.0, 1.6935),
        (33.122, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4068929A/embodiment-ii")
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
print(json.dumps(out))
