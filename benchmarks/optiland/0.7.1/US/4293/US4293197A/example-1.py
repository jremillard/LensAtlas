"""US4293197A/example-1: telephoto lens, 8 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.45, 3.79, (1.497, 81.3)),  # 1
    (-373.8, 0.03, None),
    (27.31, 3.08, (1.497, 81.3)),
    (162.76, 1.88, None),
    (-335.17, 1.64, (1.8061, 40.9)),  # 5
    (27.03, 0.03, None),
    (14.07, 3.79, (1.497, 81.3)),
    (46.93, 13.96, None),
    (INF, 1.0, None),  # 9: stop
    (-13.97, 1.11, (1.79952, 42.2)),  # 10
    (7.12, 0.0, None),
    (7.12, 1.81, (1.5927, 35.3)),
    (-29.56, 11.71, None),
    (-15.42, 0.76, (1.883, 40.8)),
    (-178.5, 0.64, None),  # 15
    (59.84, 1.87, (1.69895, 30.1)),
    (-16.86, 13.271, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4293197A/example-1")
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
