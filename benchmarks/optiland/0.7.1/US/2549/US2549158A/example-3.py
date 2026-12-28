"""US2549158A/example-3: eyepiece, 6 elements, 100 mm. Optiland 0.7.1.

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
    (-241, 45.1, (1.62, 36.3)),  # 1: stop
    (-80.3, 3.4, (1.6889, 31.1)),
    (307.2, 52.1, (1.6073, 59.5)),
    (-176.7, 0.9, None),
    (550.5, 31.6, (1.6073, 59.5)),  # 5
    (-329.5, 0.8, None),
    (190.8, 30.2, (1.6073, 59.5)),
    (INF, 0.6, None),
    (98.7, 42.3, (1.6073, 59.5)),
    (104.6, 65.5695, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2549158A/example-3")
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
