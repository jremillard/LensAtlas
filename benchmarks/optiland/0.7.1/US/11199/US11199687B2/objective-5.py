"""US11199687B2/objective-5: microscope objective, 12 elements, 8.9986 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 16.1975

ROWS = [  # radius, thickness, index
    (18.6541, 2.0155, 1.43985),  # 1
    (38.5353, 0.2012, None),
    (9.4344, 3.9492, 1.74341),
    (16.574, 0.9979, 1.77621),
    (6.6741, 5.5547, None),  # 5
    (-8.4946, 1.4815, 1.64132),
    (27.8, 5.2164, 1.49846),
    (-11.2126, 0.789, None),
    (14.461, 6.2785, 1.43985),
    (-12.4281, 1.0, 1.64132),  # 10
    (15.1492, 3.6647, 1.43985),
    (-95.1016, 0.25, None),
    (18.4167, 1.0, 1.64132),
    (8.9286, 7.2559, 1.57098),
    (-33.2321, 0.25, None),  # 15
    (6.7317, 4.728, 1.69841),
    (8.1816, 0.25, None),
    (4.473, 3.836, 1.69841),
    (3.2439, 0.7, None),
    (INF, 0.17, 1.52626),  # 20
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11199687B2/objective-5")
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
out["fg1"] = value(build(ROWS[15:19]).paraxial.f2())
out["fg2"] = value(build(ROWS[8:15]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:8]).paraxial.f2())
print(json.dumps(out))
