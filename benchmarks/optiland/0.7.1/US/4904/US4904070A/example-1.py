"""US4904070A/example-1: telephoto lens, 8 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.513, 4.12, (1.497, 81.6)),  # 1
    (-61.263, 5.68, None),
    (-38.8, 1.02, (1.7432, 49.3)),
    (74.986, 0.17, None),
    (33.257, 3.38, (1.497, 81.6)),  # 5
    (-74.428, 21.09, None),
    (14.955, 0.76, (1.6935, 53.2)),
    (8.818, 2.46, (1.48749, 70.2)),
    (37.668, 7.03, None),
    (-51501.726, 0.67, (1.78472, 25.7)),  # 10
    (-50.118, 0.51, (1.58913, 61.2)),
    (13.345, 9.34, None),
    (INF, 2.0, None),  # 13: stop
    (-27.743, 0.85, (1.5927, 35.3)),
    (-19.183, 22.2737, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4904070A/example-1")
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
