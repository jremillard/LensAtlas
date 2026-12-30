"""Telephoto lens, 11 elements, 1000 mm, f/8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (INF, 12.94, 1.48749),  # 1
    (-519.688, 1.12, None),
    (811.016, 21.57, 1.497),
    (-398.26, 13.0, None),
    (-353.862, 9.49, 1.7859),  # 5
    (1949.199, 5.69, None),
    (260.94, 19.41, 1.497),
    (1790.102, 248.53, None),
    (106.726, 8.74, 1.51118),
    (465.894, 3.4, None),  # 10
    (268.955, 3.97, 1.816),
    (72.264, 8.77, 1.50137),
    (194.506, 14.74, None),
    (204.238, 3.28, 1.6134),
    (75.801, 6.63, 1.5927),  # 15
    (178.096, 29.51, None),
    (279.654, 4.17, 1.74),
    (-1790.102, 3.02, 1.713),
    (120.436, 275.147198, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4468099A/example-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
