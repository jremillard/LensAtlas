"""US3806231A/example-1: microscope objective, 9 elements, 5.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.61, 1.24, (1.48656, 84.5)),  # 1: stop
    (-12.91, 0.16, None),
    (4.52, 2.7, (1.618, 63.4)),
    (2.463, 1.53, None),
    (-2.656, 3.4, (1.6727, 32.1)),  # 5
    (9.46, 3.5, (1.48656, 84.5)),
    (-6.16, 0.2, None),
    (35.78, 0.64, (1.6134, 43.8)),
    (9.49, 2.11, (1.43389, 95.2)),
    (-10.93, 0.13, None),  # 10
    (9.83, 1.3, (1.43389, 95.2)),
    (-39.51, 0.2, None),
    (16.42, 1.2, (1.48656, 84.5)),
    (-25.05, 0.2, None),
    (4.74, 1.8, (1.56384, 60.7)),  # 15
    (7.65, 3.7465, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3806231A/example-1")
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
