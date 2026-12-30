"""Camera lens, 6 elements, 100 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (25.586, 7.512, 1.65844),  # 1
    (231.065, 0.0, None),
    (231.065, 1.841, 1.59551),
    (21.401, 2.91, None),
    (57.402, 5.387, 1.63854),  # 5
    (130.445, 7.822, None),
    (-31.474, 3.978, 1.63854),
    (-21.936, 1.734, None),
    (-16.342, 2.099, 1.59551),
    (-114.086, 0.0, None),  # 10
    (-114.086, 7.002, 1.65844),
    (-23.253, 106.069937, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6310734B1/example-5")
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
