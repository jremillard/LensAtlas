"""Zoom eyepiece, 7 elements, 60.6 to 25.7 mm, f/3 to 1.5. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d13
    1: (20.7, 2.0, 36.640997),
    2: (5.57, 17.13, 34.08),
}


def rows(d2, d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (34.77, 4.0, 1.60311),  # 1
        (-1313.55, d2, None),
        (-50.204, 1.5, 1.744),
        (42.615, 3.39, None),
        (-26.724, 1.5, 1.65844),  # 5
        (-323.65, d6, None),
        (65.354, 9.0, 1.49176),
        (-41.905, 0.2, None),
        (300.08, 3.5, 1.78472),
        (45.0, 12.9, 1.62041),  # 10
        (-45.0, 0.2, None),
        (40.0, 8.8, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124985A/embodiment-2")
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
