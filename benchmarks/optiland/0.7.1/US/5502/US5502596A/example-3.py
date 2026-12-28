"""US5502596A/example-3: microscope objective, 13 elements, 4.5 mm, NA 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius, thickness, index
    (8.2093, 4.2, 1.726),  # 1
    (-24.9475, 1.0, 1.51633),
    (4.8304, 5.6084, None),
    (-3.5017, 2.29, 1.52944),
    (19.6935, 6.4306, 1.56907),  # 5
    (-7.2541, 0.4, None),
    (-12.1356, 1.0, 1.52944),
    (8.4245, 5.7, 1.43875),
    (-10.3432, 0.2, None),
    (22.3301, 1.7, 1.6134),  # 10
    (11.3256, 6.3, 1.43875),
    (-9.4123, 1.0, 1.6134),
    (-67.0214, 0.2, None),
    (9.9807, 3.5, 1.497),
    (182.1012, 0.334, None),  # 15
    (6.001, 3.0, 1.56907),
    (13.6805, 0.1756, None),
    (3.58, 3.2, 1.7865),
    (0.9827, 0.8, 1.51633),
    (INF, 0.1553, 1.51548),  # 20
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5502596A/example-3")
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
