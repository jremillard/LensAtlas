"""Camera lens, 6 elements, 100 mm, f/6.3. Optiland 0.7.1.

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
    (25.548, 7.646, 1.5924),  # 1
    (128.742, 0.0, None),
    (128.742, 3.134, 1.54814),
    (22.394, 2.131, None),
    (71.254, 4.801, 1.713),  # 5
    (209.833, 9.15, None),
    (-32.109, 4.801, 1.713),
    (-23.403, 2.131, None),
    (-16.154, 3.134, 1.54814),
    (-93.621, 0.0, None),  # 10
    (-93.621, 7.646, 1.5924),
    (-23.221, 117.591663, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6310734B1/example-7")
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
