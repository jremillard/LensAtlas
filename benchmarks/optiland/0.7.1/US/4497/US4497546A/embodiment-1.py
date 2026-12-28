"""US4497546A/embodiment-1: eyepiece, 6 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-139.822, 2.3, (1.56873, 63.16)),  # 1: stop
    (22.85, 7.2, (1.70154, 41.24)),
    (-64.729, 21.29, None),
    (-29.247, 3.0, (1.76182, 26.52)),
    (21.633, 9.8, (1.56873, 63.16)),  # 5
    (-28.463, 1.3, None),
    (47.518, 4.0, (1.64, 60.09)),
    (-74.266, 0.2, None),
    (21.33, 4.51, (1.804, 46.57)),
    (49.878, 16.3089, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4497546A/embodiment-1")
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
