"""US20180364466A1/example-2: microscope objective, 11 elements, 3.628 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.628 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.0271, 1.0, (1.7725, 49.6)),  # 1: stop
    (5.4477, 3.222, (1.8081, 22.76)),
    (INF, 1.823, None),
    (-7.054, 5.149, (1.48749, 70.23)),
    (6.3486, 6.27, (1.497, 81.54)),  # 5
    (-11.5352, 0.3, None),
    (38.588, 1.3, (1.65412, 39.68)),
    (9.2601, 4.432, (1.43875, 94.93)),
    (-21.1726, 0.3, None),
    (16.0599, 5.038, (1.43875, 94.93)),  # 10
    (-9.1992, 1.4, (1.762, 40.1)),
    (INF, 0.4, None),
    (15.2733, 1.5, (1.56883, 56.36)),
    (8.5948, 6.122, (1.43875, 94.93)),
    (-14.3452, 0.4, None),  # 15
    (8.338, 3.941, (1.816, 46.62)),
    (25.6575, 5.5928, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20180364466A1/example-2")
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
