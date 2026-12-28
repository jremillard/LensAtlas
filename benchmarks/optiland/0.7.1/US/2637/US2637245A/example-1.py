"""US2637245A/example-1: eyepiece, 5 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-118.9, 10.1, (1.7283, 28.3)),  # 1: stop
    (118.9, 20.03, None),
    (-200.3, 26.29, (1.5163, 64)),
    (-60.08, 0.25, None),
    (130.2, 25.03, (1.6204, 60.3)),  # 5
    (-938.8, 12.52, (1.7283, 28.3)),
    (182.7, 28.79, (1.6204, 60.3)),
    (-142.7, 137.4799, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2637245A/example-1")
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
