"""US2645973A/embodiment-1: camera lens, 7 elements, 1 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.822, 0.105, (1.6228, 56.9)),  # 1
    (9.5, 0.002, None),
    (0.44, 0.085, (1.6385, 55.5)),
    (0.805, 0.19, (1.5163, 64)),
    (-1.85, 0.02, (1.6889, 31.1)),  # 5
    (0.252, 0.1071, None),
    (INF, 0.0829, None),  # 7: stop
    (-0.31, 0.015, (1.5317, 48.9)),
    (0.572, 0.103, (1.6584, 50.8)),
    (-0.44, 0.002, None),  # 10
    (1.5, 0.06, (1.6385, 55.5)),
    (-0.846, 0.527, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2645973A/embodiment-1")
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
