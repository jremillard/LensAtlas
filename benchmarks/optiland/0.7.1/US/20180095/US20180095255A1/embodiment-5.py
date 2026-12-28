"""US20180095255A1/embodiment-5: camera lens, 9 elements, -71.77 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = -71.77 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (106.109, 1.0, (1.816, 46.62)),  # 1: stop
    (20.128, 10.04, (1.54814, 45.79)),
    (-45.667, 1.62, None),
    (-47.041, 1.0, (1.755, 52.32)),
    (24.452, 6.39, (1.66565, 35.64)),  # 5
    (-61.41, 12.01, None),
    (-50.454, 1.4, (2.00069, 25.46)),
    (104.651, 8.89, (1.6546, 37.95)),
    (-24.422, 0.25, None),
    (-38.12, 1.2, (1.59282, 68.63)),  # 10
    (53.263, 0.25, None),
    (38.981, 10.44, (1.48749, 70.23)),
    (-30.52, 1.7, (1.59282, 68.63)),
    (-455.01, -98.1668, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20180095255A1/embodiment-5")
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
