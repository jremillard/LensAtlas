"""US4720183A/table-2: eyepiece, 8 elements, 15.695 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.695 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-89.0778, 3.39, (1.53172, 48.76)),  # 1: stop
    (39.1137, 4.25, None),
    (-178.1556, 5.90193, (1.84666, 23.83)),
    (-32.29746, 14.11468, None),
    (-20.4, 14.99428, (1.64769, 33.85)),  # 5
    (107.188, 9.92191, None),
    (-34.4176, 11.13354, (1.62041, 60.32)),
    (-24.3384, 0.41, None),
    (540, 13.2895, (1.62041, 60.32)),
    (-80, 21.859, None),  # 10
    (67.6658, 14.6877, (1.62041, 60.32)),
    (-92, 0.41, None),
    (28.174, 12.9568, (1.62041, 60.32)),
    (-61.5188, 1.29, (1.84666, 23.83)),
    (80, 17.969, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4720183A/table-2")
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
