"""US2683396A/example-1: camera lens, 6 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.79, 6.61, (1.623, 58.1)),  # 1
    (222.62, 0.21, None),
    (43.53, 8.81, (1.6779, 55.3)),
    (158.6, 3.57, None),
    (198.03, 3.84, (1.6254, 35.6)),  # 5
    (28.98, 9.325, None),
    (INF, 9.025, None),  # 7: stop
    (-31.2, 2.28, (1.6261, 39.1)),
    (133.8, 11.45, (1.6385, 55.5)),
    (-40.95, 0.21, None),  # 10
    (221.94, 6.46, (1.6385, 55.5)),
    (-84.3, 72.492, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2683396A/example-1")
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
