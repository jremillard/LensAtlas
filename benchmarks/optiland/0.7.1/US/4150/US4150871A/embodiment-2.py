"""US4150871A/embodiment-2: microscope objective, 5 elements, 1 mm, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius, thickness, index
    (0.6668, 0.1387, 1.6425),  # 1
    (-36.3549, 0.0289, None),
    (0.4754, 0.2177, 1.62299),
    (1.3245, 0.0127, None),
    (INF, 0.1332, 1.80518),  # 5
    (0.205, 0.3806, None),
    (-1.1284, 0.1079, 1.64),
    (-0.3588, 0.0296, None),
    (0.5108, 0.0964, 1.755),
    (1.3336, 0.4083, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4150871A/embodiment-2")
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
