"""US5748380A/embodiment-1: eyepiece, 7 elements, 10.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-81.4, 1.5, (1.58913, 61.09)),  # 1: stop
    (15.71, 3.0, (1.80458, 25.5)),
    (22.99, 34.1, None),
    (-180, 5.0, (1.62041, 60.14)),
    (-29.5, 0.2, None),  # 5
    (-52.88, 1.5, (1.80458, 25.5)),
    (28.92, 10.0, (1.58913, 61.09)),
    (-30.26, 0.2, None),
    (44, 5.0, (1.62041, 60.14)),
    (-106.43, 0.2, None),  # 10
    (22.06, 4.5, (1.58913, 61.09)),
    (70, 19.7352, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5748380A/embodiment-1")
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
