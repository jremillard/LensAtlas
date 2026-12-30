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
    1: (4.76, 3.55, 53.056042),
    2: (14.33, 37.4, 19.307324),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (58.55, 4.69, 1.744),  # 1
        (4312.23, 8.64, None),
        (33.51, 6.82, 1.54771),
        (414.82, 0.57, None),
        (-3571.51, 3.74, 1.69895),  # 5
        (37.04, d6, None),
        (51.98, 1.23, 1.76182),
        (25.81, 4.71, None),
        (-102.79, 3.73, 1.84666),
        (-115.91, d10, None),  # 10
        (-35.38, 3.76, 1.54771),
        (-371.36, 1.76, None),
        (-3124.65, 6.71, 1.834),
        (-67.7, 11.26, None),
        (151.47, 10.0, 1.713),  # 15
        (-87.38, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4652091A/example-3")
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
