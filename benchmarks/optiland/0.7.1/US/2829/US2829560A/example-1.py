"""US2829560A/example-1: eyepiece, 4 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.94, 0.118, (1.7506, 27.7)),  # 1: stop
    (0.9349, 0.521, (1.517, 64.5)),
    (-1.0249, 0.0136, None),
    (1.0704, 0.225, (1.517, 64.5)),
    (4.4071, 0.0728, None),  # 5
    (1.0527, 0.219, (1.517, 64.5)),
    (3.5231, 0.8004, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2829560A/example-1")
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
