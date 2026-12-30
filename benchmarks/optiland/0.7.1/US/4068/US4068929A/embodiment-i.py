"""Telephoto lens, 7 elements, 286.3 to 272.5 mm, f/4. Optiland 0.7.1.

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
    1: (INF, 73.26, 0.97, 100.596285),
    2: (5740.13, 71.24, 2.99, 100.594045),
}


def rows(d6, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (102.622, 26.63, 1.43387),  # 1
        (-175.716, 13.88, None),
        (-139.524, 5.92, 1.7859),
        (2217.866, 9.9, None),
        (166.212, 15.84, 1.48749),  # 5
        (-1016.657, d6, None),
        (41.348, 5.5, 1.7),
        (-151.406, 0.97, None),
        (-130.593, 1.0, 1.72151),
        (178.858, d10, None),  # 10
        (300.489, 4.5, 1.72151),
        (-51.557, 1.0, 1.6935),
        (31.571, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4068929A/embodiment-i")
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
