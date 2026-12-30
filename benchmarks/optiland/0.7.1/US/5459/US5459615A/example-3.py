"""Camera lens, 8 elements, 5.22 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

ROWS = [  # radius, thickness, index
    (27.972, 1.0, 1.80235),  # 1
    (4.946, 2.0, None),
    (32.27, 1.8, 1.71736),
    (-20.734, 0.2, None),
    (63.372, 1.0, 1.7725),  # 5
    (11.673, 5.0, None),
    (-26.807, 2.0, 1.51742),
    (-6.907, 2.0, None),
    (INF, 2.0, None),
    (-5.275, 2.5, 1.785),  # 10
    (-6.0, 0.2, None),
    (9.789, 2.3, 1.785),
    (-20.227, 0.7, None),
    (-9.415, 1.5, 1.84666),
    (13.991, 0.8, None),  # 15
    (42.13, 2.5, 1.7725),
    (-11.014, 1.0, None),
    (INF, 4.2, 1.51633),
    (INF, 6.823608, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5459615A/example-3")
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
