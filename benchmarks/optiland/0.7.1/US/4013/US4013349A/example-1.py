"""US4013349A/example-1: camera lens, 10 elements, 100 mm, f/4. Optiland 0.7.1.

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
    (121.1, 6.25, (1.49782, 67)),  # 1
    (35.73, 17.4, None),
    (45.74, 16.5, (1.66892, 45)),
    (-75.3, 4.4, (1.68064, 37.2)),
    (32, 1.94, None),  # 5
    (37, 16.3, (1.6583, 57.3)),
    (-41.3, 3.13, (1.51454, 64.3)),
    (INF, 2.0, None),
    (INF, 2.65, None),  # 9: stop
    (-131.7, 5.0, (1.58913, 61.3)),  # 10
    (30.3, 19.45, (1.65113, 55)),
    (-34.88, 1.69, None),
    (-30.13, 6.9, (1.65317, 39.6)),
    (81.6, 12.86, (1.691, 54.7)),
    (-45.44, 16.31, None),  # 15
    (-33.97, 2.8, (1.6405, 58)),
    (-82, 57.348, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4013349A/example-1")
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
