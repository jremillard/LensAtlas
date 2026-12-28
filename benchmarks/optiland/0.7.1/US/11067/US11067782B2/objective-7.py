"""US11067782B2/objective-7: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (17.5338, 3.6715, 1.43875),  # 1
    (139.4376, 0.3159, None),
    (9.9631, 4.2391, 1.43875),
    (16.8587, 2.9663, 1.55836),
    (5.6757, 7.786, None),  # 5
    (-7.5244, 4.608, 1.51633),
    (10.249, 4.8816, 1.43875),
    (-11.9302, 1.6854, None),
    (20.7356, 4.8825, 1.43875),
    (-14.8109, 0.1918, None),  # 10
    (12.6676, 2.9343, 1.43875),
    (97.8095, 0.3242, None),
    (12.9556, 3.6806, 1.43875),
    (-12.5821, 4.4081, 1.6134),
    (10.3274, 3.894, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11067782B2/objective-7")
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
