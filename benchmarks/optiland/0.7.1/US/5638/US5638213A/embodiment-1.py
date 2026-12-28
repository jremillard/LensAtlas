"""US5638213A/embodiment-1: eyepiece, 7 elements, 12 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-30.159, 3.5, (1.6204, 60.1)),  # 1: stop
    (-16.987, 0.2, None),
    (579.75, 5.1, (1.6204, 60.1)),
    (-29.161, 0.2, None),
    (49.681, 9.0, (1.6204, 60.1)),  # 5
    (-21.365, 2.0, (1.8052, 25.3)),
    (-259.182, 0.2, None),
    (27.845, 4.2, (1.713, 53.9)),
    (101.559, 23.206, None),
    (-169.503, 1.5, (1.5168, 64.1)),  # 10
    (13.04, 2.5, (1.7552, 27.6)),
    (20.994, -12.7391, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5638213A/embodiment-1")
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
