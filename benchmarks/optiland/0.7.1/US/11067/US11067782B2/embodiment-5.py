"""US11067782B2/embodiment-5: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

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
    (13.3555, 3.5499, 1.43875),  # 1
    (150.4251, 0.2455, None),
    (10.3743, 4.1912, 1.43875),
    (-57.3403, 2.9219, 1.51633),
    (5.2899, 5.6266, None),  # 5
    (-7.0784, 4.4936, 1.51633),
    (9.3243, 4.8153, 1.43875),
    (-12.6425, 1.6907, None),
    (17.9913, 4.4714, 1.43875),
    (-15.4487, 0.1753, None),  # 10
    (13.1885, 2.8056, 1.43875),
    (-140.679, 0.1967, None),
    (12.5828, 3.4815, 1.43875),
    (-12.8014, 4.1434, 1.61336),
    (10.0734, 3.7134, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11067782B2/embodiment-5")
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
