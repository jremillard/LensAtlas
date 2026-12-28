"""US4483597A/embodiment-1: telephoto lens, 7 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (98.7017, 6.4, (1.497, 81.61)),  # 1
    (-886.0035, 0.7132, None),
    (68.5465, 3.2, (1.71736, 29.51)),
    (42.7293, 0.4, None),
    (42.4331, 8.0, (1.497, 81.61)),  # 5
    (123.1902, 0.7901, None),
    (36.4921, 5.2, (1.61405, 54.95)),
    (67.8212, 23.5, None),
    (INF, 3.7, None),  # 9: stop
    (275.6826, 2.4, (1.68893, 31.08)),  # 10
    (18.6995, 8.6188, None),
    (-28.3202, 2.0101, (1.6935, 53.23)),
    (-43.8107, 2.0, None),
    (55.8572, 3.2, (1.79952, 42.24)),
    (-50.934, 36.7998, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4483597A/embodiment-1")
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
