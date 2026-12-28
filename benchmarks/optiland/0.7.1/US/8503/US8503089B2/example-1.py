"""US8503089B2/example-1: eyepiece, 10 elements, 12.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (99, 5.0, (1.5168, 64.103)),  # 1: stop
    (26.4, 5.0, (1.54814, 45.793)),
    (19.8, 8.0, None),
    (-23.6, 5.5, (1.805182, 25.346)),
    (-15.3, 5.0, (1.64, 60.094)),  # 5
    (-50, 20.0, None),
    (-745, 12.0, (1.72916, 54.66)),
    (-70, 35.0, None),
    (-300, 8.0, (1.72916, 54.66)),
    (-72, 0.5, None),  # 10
    (200, 16.0, (1.64, 60.094)),
    (-38.7, 2.5, (1.805182, 25.346)),
    (-109, 0.5, None),
    (36.4, 10.0, (1.72916, 54.66)),
    (118, 0.5, None),  # 15
    (25, 7.5, (1.620409, 60.14)),
    (34, 15.6309, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8503089B2/example-1")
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
