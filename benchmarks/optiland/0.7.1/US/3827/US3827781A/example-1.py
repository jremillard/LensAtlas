"""US3827781A/example-1: camera lens, 6 elements, 100 mm, f/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 6

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.684, 2.504, (1.48749, 70.1)),  # 1
    (-86.122, 5.587, None),
    (-76.806, 1.002, (1.80452, 39.6)),
    (189.665, 0.2, None),
    (23.362, 2.337, (1.48749, 70.1)),  # 5
    (-54.291, 0.835, (1.6134, 43.8)),
    (61.567, 18.31, None),
    (INF, 15.333, None),  # 8: stop
    (-12.274, 0.584, (1.713, 54)),
    (42.912, 1.002, (1.69895, 30.1)),  # 10
    (-24.038, 22.37, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3827781A/example-1")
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
