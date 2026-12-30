"""Zoom lens, 8 elements, 100 to 150 mm, f/5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d16
    1: (4.91, 2.28, 46.803993),
    2: (14.476, 36.13, 12.980336),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (45.92, 5.32, 1.713),  # 1
        (4262.99, 13.77, None),
        (-61.85, 2.73, 1.68893),
        (75.32, 1.05, None),
        (111.98, 2.35, 1.744),  # 5
        (-71.5, d6, None),
        (36.63, 4.76, 1.76182),
        (22.91, 2.6, None),
        (-27.84, 3.57, 1.84666),
        (-35.63, d10, None),  # 10
        (-54.56, 4.71, 1.834),
        (-32.72, 8.57, None),
        (-25.4, 3.7, 1.59037),
        (-78.71, 11.22, None),
        (239.69, 11.26, 1.80069),  # 15
        (-58.59, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4652091A/example-2")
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
