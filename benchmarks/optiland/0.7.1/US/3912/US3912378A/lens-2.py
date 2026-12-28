"""US3912378A/lens-2: microscope objective, 10 elements, 1.752 mm, NA 1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.7304

ROWS = [  # radius, thickness, index
    (-4.236, 1.47, 1.57501),  # 1
    (-7.881, 0.98, 1.45609),
    (8.424, 2.3, 1.58875),
    (-6.375, 0.6, 1.0),
    (6.267, 0.5, 1.6134),  # 5
    (3.512, 2.75, 1.43387),
    (-4.535, 0.5, 1.6134),
    (680.93, 0.32, 1.0),
    (3.176, 2.57, 1.43389),
    (-4.695, 0.51, 1.589),  # 10
    (150.1, 0.13, 1.0),
    (1.503, 1.01, 1.48656),
    (2.498, 0.02, 1.0),
    (0.784, 0.83, 1.52542),
    (INF, 0.1, 1.51502),  # 15
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3912378A/lens-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
