"""US6476983B2/example-1: eyepiece, 7 elements, 11.965 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.965 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.315, 1.0, (1.48749, 70.2)),  # 1: stop
    (33.749, 2.15, None),
    (-27.454, 4.35, (1.834, 37.2)),
    (-11.85, 9.5, None),
    (-17.426, 1.3, (1.84666, 23.8)),  # 5
    (197.696, 8.0, (1.6968, 55.5)),
    (-17.58, 0.2, None),
    (INF, 4.35, (1.6968, 55.5)),
    (-35.76, 0.2, None),
    (25.434, 1.4, (1.80518, 25.4)),  # 10
    (16.518, 7.55, (1.6968, 55.5)),
    (-171.524, 14.8241, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6476983B2/example-1")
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
