"""US11199687B2/objective-2: microscope objective, 10 elements, 8.997 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 14.3952

ROWS = [  # radius, thickness, index
    (10.6176, 3.2224, 1.74341),  # 1
    (18.2915, 0.1893, None),
    (10.8089, 2.4852, 1.59143),
    (6.0703, 5.0, None),
    (-8.3092, 1.5, 1.64132),  # 5
    (16.29, 4.7937, 1.43985),
    (-11.4105, 0.244, None),
    (15.4042, 5.1873, 1.43985),
    (-13.9146, 1.5, 1.64132),
    (13.3141, 6.4511, 1.43985),  # 10
    (-16.1689, 4.5623, None),
    (18.3726, 4.1552, 1.43985),
    (-30.0054, 0.2485, None),
    (6.7957, 3.5581, 1.49846),
    (10.4984, 0.2483, None),  # 15
    (5.0543, 4.6762, 1.57098),
    (3.1129, 1.17, None),
    (INF, 0.17, 1.52626),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11199687B2/objective-2")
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
out["fg1"] = value(build(ROWS[13:17]).paraxial.f2())
out["fg2"] = value(build(ROWS[7:13]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:7]).paraxial.f2())
print(json.dumps(out))
