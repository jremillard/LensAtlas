"""US5684635A/example-1: eyepiece, 8 elements, 16.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 16.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.964, 2.0, (1.51742, 52.4)),  # 1: stop
    (18.727, 7.55, None),
    (-45.353, 13.65, (1.713, 53.8)),
    (-20.641, 3.85, None),
    (-19.165, 2.5, (1.80518, 25.4)),  # 5
    (272.02, 16.45, (1.713, 53.8)),
    (-26.859, 0.2, None),
    (267.389, 6.2, (1.6968, 55.5)),
    (-86.144, 0.2, None),
    (44.066, 5.55, (1.6968, 55.5)),  # 10
    (126.573, 0.2, None),
    (34.141, 2.0, (1.84666, 23.8)),
    (16.443, 10.0, (1.7725, 49.6)),
    (52.555, 17.7981, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5684635A/example-1")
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
