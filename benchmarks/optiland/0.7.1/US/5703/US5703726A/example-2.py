"""Camera lens, 5 elements, 6.84 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.34  # no value depends on it

ROWS = [  # radius, thickness, index
    (15.54, 1.5, 1.728),  # 1
    (6.83, 10.29, None),
    (-13.56, 3.68, 1.728),
    (-10.18, 11.09, None),
    (INF, 1.74, None),  # 5
    (5.75, 2.6, 1.728),
    (-19.53, 0.57, None),
    (-8.5, 1.5, 1.72595),
    (5.02, 0.6, None),
    (16.14, 1.86, 1.64673),  # 10
    (-7.6, 1.05, None),
    (INF, 3.56, 1.5443),
    (INF, 3.0, None),
    (INF, 0.76, 1.53338),
    (INF, 1.32, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703726A/example-2")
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
