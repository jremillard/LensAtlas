"""US5774270A/embodiment-1: eyepiece, 6 elements, 17.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 17.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-50, 1.5, (1.80458, 25.5)),  # 1: stop
    (21, 9.0, (1.62041, 60.14)),
    (-33, 0.2, None),
    (300, 6.0, (1.713, 53.93)),
    (-25, 1.5, (1.80458, 25.5)),  # 5
    (-80, 0.2, None),
    (71.5, 4.0, (1.713, 53.93)),
    (-71.5, 0.2, None),
    (23.5, 4.7, (1.62041, 60.14)),
    (357.585, 16.4181, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5774270A/embodiment-1")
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
