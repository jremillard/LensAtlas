"""US3659923A/example-1: microscope objective, 9 elements, 1.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.82 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.616, 1.807, (1.61328, 44.3)),  # 1: stop
    (5.45, 2.134, (1.75496, 27.58)),
    (INF, 13.289, None),
    (-72.3, 5.346, (1.48651, 84.47)),
    (-5.229, 1.2, (1.80491, 25.43)),  # 5
    (-14.18, 0.05, None),
    (9.862, 5.19, (1.48651, 84.47)),
    (-7.981, 1.2, (1.80491, 25.43)),
    (-13.14, 0.3, None),
    (8.166, 1.98, (1.6055, 43.93)),  # 10
    (13.14, 0.02, None),
    (3.678, 1.85, (1.6055, 43.93)),
    (5.277, 0.02, None),
    (2.155, 2.75, (1.517, 64.5)),
    (INF, 0.2043, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3659923A/example-1")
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
