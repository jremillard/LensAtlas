"""US11067782B2/objective-6: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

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
    (21.183, 3.9959, 1.43875),  # 1
    (229.4554, 0.874, None),
    (10.9548, 4.4284, 1.43875),
    (-46.0411, 3.1779, 1.51633),
    (6.796, 5.6166, None),  # 5
    (-9.024, 5.0342, 1.63775),
    (-20.5437, 3.1612, 1.43875),
    (-11.3777, 3.2449, None),
    (13.9039, 4.6858, 1.43875),
    (-40.5827, 1.2675, None),  # 10
    (16.2391, 2.0818, 1.43875),
    (162.6052, 0.2659, None),
    (9.5985, 3.535, 1.43875),
    (-15.9876, 4.6001, 1.6134),
    (7.4557, 3.2111, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11067782B2/objective-6")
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
