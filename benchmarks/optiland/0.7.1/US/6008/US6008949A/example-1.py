"""US6008949A/example-1: eyepiece, 6 elements, 25 mm. Optiland 0.7.1.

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
    (-102.02, 3.92, (1.834, 37.2)),  # 1: stop
    (-32, 8.5, None),
    (-15.5, 1.8, (1.62004, 36.3)),
    (2199.12, 0.82, None),
    (-139.43, 7.86, (1.713, 53.8)),  # 5
    (-20.32, 0.2, None),
    (35.37, 4.57, (1.7725, 49.6)),
    (344.79, 0.2, None),
    (19.15, 1.5, (1.84666, 23.8)),
    (11.1, 5.4, (1.713, 53.8)),  # 10
    (19.92, 15.8207, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6008949A/example-1")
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
