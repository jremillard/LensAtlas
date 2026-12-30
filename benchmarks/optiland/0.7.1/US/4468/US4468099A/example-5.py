"""Camera lens, 11 elements, 1160 mm, f/5.7. Optiland 0.7.1.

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
    (INF, 15.0, 1.48749),  # 1
    (-590.82, 1.3, None),
    (955.42, 25.0, 1.497),
    (-472.61, 17.09, None),
    (-410.14, 11.0, 1.7859),  # 5
    (2337.7, 9.5, None),
    (299.67, 22.5, 1.497),
    (2040.02, 289.47, None),
    (112.814, 11.21, 1.50137),
    (624.32, 3.99, None),  # 10
    (337.014, 4.6, 1.816),
    (78.417, 9.77, 1.50137),
    (174.397, 14.82, None),
    (228.58, 3.8, 1.6134),
    (82.253, 9.0, 1.5927),  # 15
    (255.557, 31.77, None),
    (323.832, 4.84, 1.74),
    (-1671.06, 3.5, 1.713),
    (136.9, 313.9265, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4468099A/example-5")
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
