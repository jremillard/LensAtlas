"""US2641966A/example-1: camera lens, 6 elements, 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (72.98, 8.95, (1.622, 53.1)),  # 1
    (316.79, 0.2, None),
    (35.88, 12.75, (1.622, 53.1)),
    (INF, 2.0, (1.596, 32.9)),
    (23.91, 10.0, None),  # 5
    (INF, 10.0, None),  # 6: stop
    (-26.92, 2.0, (1.667, 33.1)),
    (-140.26, 12.15, (1.617, 54)),
    (-35.88, 0.2, None),
    (1040.58, 7.55, (1.613, 58.6)),  # 10
    (-57.43, 73.6919, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2641966A/example-1")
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
