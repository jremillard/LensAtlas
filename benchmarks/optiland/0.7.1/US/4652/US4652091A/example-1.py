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
    1: (4.13, 3.78, 53.981981),
    2: (13.69, 37.63, 20.207333),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (42.98, 6.51, 1.713),  # 1
        (1359.36, 16.1, None),
        (-47.51, 0.98, 1.68893),
        (71.1, 0.28, None),
        (97.53, 2.22, 1.744),  # 5
        (-62.76, d6, None),
        (38.74, 1.16, 1.76182),
        (22.83, 4.97, None),
        (-84.8, 3.73, 1.84666),
        (-108.67, d10, None),  # 10
        (-32.96, 3.73, 1.54771),
        (481.3, 0.19, None),
        (553.87, 7.49, 1.834),
        (-61.86, 11.37, None),
        (184.33, 10.56, 1.713),  # 15
        (-74.38, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4652091A/example-1")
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
