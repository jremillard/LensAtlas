"""Ultraviolet microscope objective, 20x, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.25  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (-0.846, 0.225, 1.50745),  # 1
    (18.791, 0.277, 1.4673),
    (-1.192, 0.462, None),
    (1.656, 0.324, 1.4673),
    (-8.381, 1.641, None),  # 5
    (1.634, 0.341, 1.41892),
    (-0.792, 0.093, 1.50745),
    (0.499, 0.231, 1.4673),
    (-4.795, 0.009, None),
    (0.985, 0.195, 1.4673),  # 10
    (-0.742, 0.114, 1.50745),
    (1.58, 0.019, None),
    (0.327, 0.423, 1.41892),
    (-1.532, 0.121, 1.50745),
    (0.281, 0.052, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142409A/embodiment-2")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
