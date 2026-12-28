"""US4553823A/embodiment-1: camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.4306, 0.0638, (1.7725, 49.6)),  # 1
    (-5.8384, 0.003, None),
    (0.4423, 0.0876, (1.79952, 42.2)),
    (0.8928, 0.0155, None),
    (2.4975, 0.0597, (1.69895, 30.1)),  # 5
    (0.3489, 0.08, None),
    (INF, 0.0899, None),  # 7: stop
    (-0.3137, 0.0309, (1.6727, 32.1)),
    (-0.8855, 0.0633, (1.7725, 49.6)),
    (-0.4636, 0.0031, None),  # 10
    (-2.2632, 0.0453, (1.7725, 49.6)),
    (-0.5787, 0.0031, None),
    (-1.6914, 0.0329, (1.56873, 63.1)),
    (-0.7423, 0.0252, (1.69895, 30.1)),
    (-0.9305, 0.7543, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4553823A/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
