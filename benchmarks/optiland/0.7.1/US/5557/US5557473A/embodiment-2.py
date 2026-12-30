"""Camera lens, 6 elements, 28.6 mm, f/2.86. Optiland 0.7.1.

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
    (143.818, 3.0, 1.57501),  # 1
    (-682.265, 0.2, None),
    (53.361, 2.0, 1.6968),
    (14.562, 19.49, None),
    (INF, 1.6, None),  # 5
    (24.471, 10.2, 1.744),
    (-48.509, 1.5, None),
    (INF, 3.5, None),
    (-22.306, 2.4, 1.7847),
    (34.717, 1.15, None),  # 10
    (-69.907, 2.2, 1.6968),
    (-20.29, 0.1, None),
    (82.166, 2.6, 1.7335),
    (-47.883, 38.07, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5557473A/embodiment-2")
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
