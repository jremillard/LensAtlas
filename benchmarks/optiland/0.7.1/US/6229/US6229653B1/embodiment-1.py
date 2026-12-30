"""Telescope with zoom eyepiece, 8 to 20 times. Optiland 0.7.1.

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

POSITIONS = {  # d7, d10, d13, d15
    1: (10.66, 10.51, 0.4, 18.87),
    2: (6.55, 23.746, 4.506, 5.638),
    3: (5.238, 34.112, 0.4, 0.69),
}


def rows(d7, d10, d13, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (59.2, 4.8, 1.51633),  # 1
        (-43.195, 1.8, 1.62004),
        (-158.49, 36.17, None),
        (INF, 34.0, 1.56883),
        (INF, 2.0, None),  # 5
        (INF, 30.0, 1.56883),
        (INF, d7, None),
        (-11.336, 2.8, 1.84666),
        (-7.6, 1.3, 1.51633),
        (17.179, d10, None),  # 10
        (-430.16, 1.6, 1.84666),
        (18.768, 9.9, 1.6968),
        (-18.768, d13, None),
        (34.7, 4.26, 1.60311),
        (-60.5, d15, None),  # 15
        (17.494, 2.5, 1.51633),
        (31.3, 13.7, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6229653B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_objective"] = focal_length(build(table[0:3]))
out["f_eyepiece_1"] = focal_length(build(table[7:17]))
table = rows(*POSITIONS[2])
out["f_eyepiece_2"] = focal_length(build(table[7:17]))
table = rows(*POSITIONS[3])
out["f_eyepiece_3"] = focal_length(build(table[7:17]))
print(json.dumps(out))
