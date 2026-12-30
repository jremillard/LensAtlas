"""Zoom lens, 7 elements, 100 to 150 mm, f/5 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d14
    1: (5.05, 4.31, 54.764918),
    2: (14.62, 38.16, 20.946457),
}


def rows(d6, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (43.31, 6.88, 1.713),  # 1
        (2581.29, 16.82, None),
        (-41.51, 0.95, 1.68893),
        (70.08, 0.28, None),
        (113.59, 2.4, 1.744),  # 5
        (-50.05, d6, None),
        (56.72, 1.34, 1.76182),
        (25.75, 4.89, None),
        (-50.15, 3.77, 1.84666),
        (-51.57, d10, None),  # 10
        (-25.6, 3.816, 1.713),
        (-32.41, 11.297, None),
        (235.78, 11.25, 1.834),
        (-65.41, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4652091A/example-4")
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
