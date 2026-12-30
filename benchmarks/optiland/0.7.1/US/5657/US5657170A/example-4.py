"""Camera lens, 5 elements, 7.64 mm, f/3.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.38  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.3, None),  # 1
    (INF, 0.4, None),
    (8.263, 1.2, 1.8061),
    (-11.305, 0.82, None),
    (-6.702, 0.61, 1.80518),  # 5
    (5.92, 0.81, None),
    (-6.9, 2.76, 1.8042),
    (-5.644, 0.15, None),
    (13.598, 0.6, 1.84666),
    (6.833, 3.6, 1.7725),  # 10
    (-9.899, 1.0, None),
    (INF, 3.62, 1.5168),
    (INF, 3.143278, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5657170A/example-4")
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
