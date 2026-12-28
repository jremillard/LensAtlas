"""US11199687B2/objective-3: microscope objective, 10 elements, 8.997 mm, NA 0.8. Optiland 0.7.1.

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
    (10.6108, 3.2279, 1.74341),  # 1
    (18.1664, 0.1901, None),
    (10.608, 2.4864, 1.59143),
    (6.058, 5.0, None),
    (-8.5603, 1.5, 1.64132),  # 5
    (13.7829, 4.9015, 1.43985),
    (-12.2969, 0.2446, None),
    (15.8537, 5.1488, 1.43985),
    (-13.8407, 1.5, 1.64132),
    (13.8407, 5.8149, 1.43985),  # 10
    (-15.8841, 4.7103, None),
    (20.4865, 3.9849, 1.43985),
    (-26.9829, 0.2502, None),
    (7.1646, 3.9975, 1.49846),
    (10.7156, 0.2496, None),  # 15
    (5.1068, 4.8148, 1.59446),
    (3.2576, 1.17, None),
    (INF, 0.17, 1.52626),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11199687B2/objective-3")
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
