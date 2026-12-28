"""US1479229A/example-4: eyepiece, 4 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (102.95, 18.5, (1.5726, 57.5)),  # 1: stop
    (-72.97, 4.0, (1.6031, 36.9)),
    (-16858.9, 0.2, None),
    (102.95, 18.5, (1.5726, 57.5)),
    (-72.97, 4.0, (1.6031, 36.9)),  # 5
    (-16858.9, 77.2818, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US1479229A/example-4")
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
