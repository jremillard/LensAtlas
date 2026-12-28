"""US5227918A/embodiment-1: eyepiece, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.5061, 0.08, (1.60342, 38.01)),  # 1: stop
    (1.8615, 0.1754, None),
    (-2.9414, 0.1202, (1.7552, 27.51)),
    (1.4799, 0.3304, (1.60311, 60.7)),
    (-1.0382, 0.012, None),  # 5
    (1.2453, 0.332, (1.6935, 50.81)),
    (-2.4484, 0.012, None),
    (1.0943, 0.36, (1.60311, 60.7)),
    (-0.9415, 0.1275, (1.7495, 35.27)),
    (1.3548, 0.8739, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5227918A/embodiment-1")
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
