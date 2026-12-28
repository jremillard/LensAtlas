"""US4556295A/example-1: telephoto lens, 10 elements, 195 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 195 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.184, 8.578, (1.618, 63.4)),  # 1
    (639.967, 0.2, None),
    (39.074, 9.039, (1.43387, 95.2)),
    (-476.693, 1.313, None),
    (-256.327, 3.19, (1.834, 37.2)),  # 5
    (35.458, 0.15, None),
    (23.142, 8.41, (1.43387, 95.2)),
    (131.889, 13.474, None),
    (-235.363, 1.7, (1.804, 46.6)),
    (13.838, 5.876, (1.6398, 34.5)),  # 10
    (-39.056, 1.876, None),  # 11: stop
    (-30.538, 1.38, (1.804, 46.6)),
    (26.996, 4.514, (1.5927, 35.3)),
    (-21.918, 1.883, None),
    (-16.202, 1.36, (1.804, 46.6)),  # 15
    (-96.073, 10.558, None),
    (52.324, 3.433, (1.48749, 70.1)),
    (-1000, 40.113, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4556295A/example-1")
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
