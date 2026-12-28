"""US5812324A/embodiment-1: eyepiece, 6 elements, 15 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-35, 1.4, (1.517, 64.1)),  # 1: stop
    (16.3, 2.5, (1.805, 25.5)),
    (25.6, 12.6, None),
    (-88.1, 7.5, (1.62, 60.1)),
    (-24.1, 0.2, None),  # 5
    (48.8, 9.4, (1.62, 60.1)),
    (-17.1, 1.5, (1.805, 25.5)),
    (-47.8, 0.2, None),
    (26.9, 4.8, (1.62, 60.1)),
    (-174.3, 18.4366, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5812324A/embodiment-1")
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
