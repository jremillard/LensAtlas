"""Camera lens, 7 elements, 6.035 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.3  # no value depends on it

ROWS = [  # radius, thickness, index
    (12.502, 0.8, 1.65844),  # 1
    (7.757, 1.5, None),
    (23.343, 1.7, 1.80518),
    (-55.611, 0.2, None),
    (6.965, 0.7, 1.72),  # 5
    (3.436, 6.06, None),
    (-5.912, 1.5, 1.58913),
    (-5.127, 4.02, None),
    (100.031, 0.6, 1.84666),
    (6.788, 2.6, 1.7725),  # 10
    (-12.521, 0.2, None),
    (19.019, 1.4, 1.7859),
    (-89.125, 5.31, None),
    (INF, 1.0, 1.52),
    (INF, 0.0, None),  # 15
    (INF, 3.31, 1.5488),
    (INF, 0.2, None),
    (INF, 0.75, 1.51633),
    (INF, 1.365517, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6320607B1/example-1")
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
