"""US11402618B2/embodiment-2: microscope objective, 8 elements, 45 mm, NA 0.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (13.6097, 2.9823, 1.49846),  # 1
    (200.8748, 0.2014, None),
    (21.792, 3.5088, 1.53947),
    (-23.1614, 1.2008, 1.48915),
    (23.0739, 0.8301, None),  # 5
    (8.8717, 2.643, 1.43985),
    (-20.7121, 2.5618, 1.65141),
    (5.7921, 1.8251, None),
    (-9.4125, 1.3352, 1.69979),
    (23.1155, 3.2518, 1.49846),  # 10
    (-10.4868, 9.5453, None),
    (13.5456, 3.6835, 1.50738),
    (INF, 13.8354, None),
    (INF, 0.17, 1.52626),
    (INF, 0.00345, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11402618B2/embodiment-2")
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
out["fg1"] = value(build(ROWS[8:12]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:8]).paraxial.f2())
print(json.dumps(out))
