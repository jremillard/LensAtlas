"""Camera lens, 8 elements, 100 mm, f/4. Optiland 0.7.1.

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
    (28.87, 3.79, 1.497),  # 1
    (-336.14, 0.03, None),
    (25.35, 2.77, 1.497),
    (123.26, 2.07, None),
    (-595.13, 1.68, 1.8061),  # 5
    (24.55, 0.03, None),
    (14.33, 3.56, 1.497),
    (54.26, 15.05, None),
    (-14.66, 1.05, 1.7725),
    (8.14, 0.0, None),  # 10
    (8.14, 1.8, 1.58144),
    (-27.32, 11.48, None),
    (-13.33, 0.69, 1.816),
    (-381.73, 0.59, None),
    (45.68, 1.6, 1.71736),  # 15
    (-21.49, 13.157075, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4293197A/example-3")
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
