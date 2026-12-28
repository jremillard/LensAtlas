"""US4390250A/embodiment-1: camera lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.354, 8.48, (1.7725, 49.66)),  # 1
    (72.216, 3.81, None),
    (-219.771, 2.93, (1.84666, 23.9)),
    (88.278, 5.81, None),
    (62.729, 5.87, (1.72, 43.7)),  # 5
    (-159.925, 3.28, None),
    (INF, 3.29, None),  # 7: stop
    (-154.973, 5.87, (1.74, 28.29)),
    (-208.075, 11.53, None),
    (-19.275, 3.52, (1.68893, 31.08)),  # 10
    (-40.914, 2.85, None),
    (-156.17, 10.27, (1.80518, 25.43)),
    (-70.171, 33.9384, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4390250A/embodiment-1")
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
