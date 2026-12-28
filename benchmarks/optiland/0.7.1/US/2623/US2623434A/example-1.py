"""US2623434A/example-1: camera lens, 5 elements, 17.5 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 17.5 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.1, 1.46, (1.6716, 47.5)),  # 1
    (11.66, 0.1, None),
    (5.41, 1.62, (1.617, 55)),
    (6.51, 0.5, (1.649, 33.8)),
    (3.29, 3.43, None),  # 5
    (INF, 2.06, None),  # 6: stop
    (-25.76, 0.73, (1.689, 30.9)),
    (15.78, 2.41, (1.6716, 47.5)),
    (-6.51, 14.9107, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2623434A/example-1")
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
