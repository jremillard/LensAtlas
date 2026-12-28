"""US11067782B2/embodiment-8: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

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
    (14.2837, 3.5105, 1.43875),  # 1
    (144.4003, 0.215, None),
    (10.712, 4.1471, 1.43875),
    (-54.2094, 2.8725, 1.51633),
    (5.5953, 5.8224, None),  # 5
    (-8.4458, 5.8284, 1.51633),
    (9.9671, 4.8008, 1.43875),
    (-15.7239, 0.0581, None),
    (17.4232, 4.4162, 1.43875),
    (-15.0797, 0.0001, None),  # 10
    (17.1406, 2.7668, 1.43875),
    (837.7759, 0.0001, None),
    (12.494, 3.5178, 1.43875),
    (-11.7905, 5.8285, 1.55836),
    (10.3542, 3.6982, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11067782B2/embodiment-8")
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
