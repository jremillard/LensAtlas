"""US4720183A/table-1: eyepiece, 8 elements, 15.695 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.695 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-56.3118, 3.39373, (1.53996, 59.71)),  # 1: stop
    (46.2614, 4.1225, None),
    (-221.12, 5.86885, (1.84666, 23.83)),
    (-33.9786, 14.06033, None),
    (-23.38768, 3.57986, (1.62004, 36.37)),  # 5
    (83.8454, 11.6589, None),
    (-26.7386, 10.75047, (1.62041, 60.32)),
    (-23.4904, 0.41, None),
    (-4353.465, 12.4375, (1.62041, 60.32)),
    (-50.5861, 24.826, None),  # 10
    (57.4022, 14.0534, (1.62041, 60.32)),
    (-104.509, 0.41, None),
    (25.6419, 12.152, (1.63854, 55.42)),
    (-59.6482, 1.294, (1.80518, 25.43)),
    (46.1346, 16.2116, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4720183A/table-1")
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
