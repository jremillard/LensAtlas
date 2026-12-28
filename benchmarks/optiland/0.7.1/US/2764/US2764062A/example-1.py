"""US2764062A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.267, 1.895, (1.72342, 38)),  # 1
    (25.576, 8.971, (1.717, 47.9)),
    (448.298, 5.812, None),
    (-82.048, 1.706, (1.62536, 35.6)),
    (33.138, 5.77, None),  # 5
    (INF, 2.0, None),  # 6: stop
    (4482.98, 1.769, (1.58144, 40.8)),
    (38.822, 9.729, (1.717, 47.9)),
    (-55.631, 80.2441, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2764062A/example-1")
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
