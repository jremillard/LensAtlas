"""US11199687B2/objective-4: microscope objective, 12 elements, 8.9988 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 15.298

ROWS = [  # radius, thickness, index
    (12.7409, 2.9988, 1.74341),  # 1
    (21.0854, 1.3242, None),
    (13.4504, 2.6098, 1.69841),
    (8.3089, 5.0, None),
    (-10.9614, 1.1435, 1.64132),  # 5
    (67.6, 4.1074, 1.43985),
    (-16.3026, 0.2492, None),
    (29.7436, 5.9691, 1.43985),
    (-9.93, 1.0, 1.69841),
    (-22.7822, 0.9421, None),  # 10
    (15.2057, 4.7007, 1.43985),
    (-15.2557, 1.0, 1.64132),
    (11.6092, 6.0293, 1.43985),
    (-27.1383, 1.7119, None),
    (20.2765, 2.7596, 1.59446),  # 15
    (-33.4843, 0.2469, None),
    (5.2556, 3.1935, 1.59446),
    (9.0625, 0.2458, None),
    (6.4593, 3.4603, 1.69841),
    (2.8204, 0.6993, None),  # 20
    (INF, 0.17, 1.52626),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11199687B2/objective-4")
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
