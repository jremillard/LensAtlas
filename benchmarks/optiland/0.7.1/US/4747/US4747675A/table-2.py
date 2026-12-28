"""US4747675A/table-2: eyepiece, 8 elements, 10 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.94, 0.94, (1.6727, 32.2)),  # 1: stop
    (17.67, 6.38, (1.6204, 60.3)),
    (-12.94, 0.44, None),
    (-58.39, 3.63, (1.6204, 60.3)),
    (-22.15, 0.44, None),  # 5
    (73.57, 9.57, (1.6204, 60.3)),
    (-17.67, 1.38, (1.7174, 29.5)),
    (-58.39, 0.44, None),
    (27.95, 6.82, (1.6204, 60.3)),
    (-73.57, 22.84, None),  # 10
    (-14.09, 1.88, (1.7883, 47.4)),
    (33.63, 6.88, (1.7552, 27.6)),
    (-46.46, -15.5717, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4747675A/table-2")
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
