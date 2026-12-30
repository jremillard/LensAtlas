"""Zoom lens, 10 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. Optiland 0.7.1.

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

POSITIONS = {  # d6, d19
    1: (18.061, 9.944316),
    2: (2.179, 16.32578),
}


def rows(d6, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (51.318, 1.5, 1.83481),  # 1
        (22.505, 12.034, None),
        (21.453, 3.662, 1.78472),
        (70.06, 0.741, None),
        (-232.134, 2.0, 1.834),  # 5
        (30.666, d6, None),
        (580.397, 2.0, 1.8061),
        (-46.329, 0.389, None),
        (30.806, 1.708, 1.834),
        (78.051, 0.2, None),  # 10
        (16.583, 5.353, 1.7859),
        (-29.458, 1.4, 1.84666),
        (15.949, 5.88, None),
        (32.531, 1.81, 1.7552),
        (12.142, 4.184, None),  # 15
        (20.246, 5.832, 1.834),
        (-46.848, 2.353, None),
        (-63.241, 2.0, 1.76182),
        (439.647, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889416A/example-7")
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
print(json.dumps(out))
