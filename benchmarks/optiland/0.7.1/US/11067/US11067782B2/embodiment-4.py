"""US11067782B2/embodiment-4: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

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
    (13.5017, 3.5384, 1.43875),  # 1
    (158.3129, 0.2339, None),
    (10.0404, 4.1801, 1.43875),
    (-87.2733, 2.9098, 1.51633),
    (5.1999, 5.6758, None),  # 5
    (-6.9847, 4.4906, 1.51633),
    (9.318, 4.8135, 1.43875),
    (-12.6359, 1.6895, None),
    (18.5509, 4.4859, 1.43875),
    (-15.2675, 0.193, None),  # 10
    (15.6301, 2.8107, 1.43875),
    (-107.4935, 0.2021, None),
    (11.5383, 3.4864, 1.497),
    (-13.2284, 4.1728, 1.63775),
    (9.2228, 3.6607, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11067782B2/embodiment-4")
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
