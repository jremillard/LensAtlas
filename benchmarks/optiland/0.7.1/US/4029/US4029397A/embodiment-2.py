"""US4029397A/embodiment-2: camera lens, 12 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (569.68, 18.66, (1.834, 37.19)),  # 1
    (1312.9, 1.1, None),
    (172.2, 8.78, (1.67, 57.33)),
    (69.51, 26.89, None),
    (178.55, 8.67, (1.67, 57.33)),  # 5
    (99.74, 23.27, None),
    (426.56, 23.33, (1.804, 46.57)),
    (-2013.62, 1.1, None),
    (106.36, 5.49, (1.6968, 55.62)),
    (56.06, 9.93, None),  # 10
    (149.21, 5.49, (1.6968, 55.62)),
    (52.82, 45.39, (1.5927, 35.24)),
    (2175.7, 7.745, None),
    (INF, 7.745, None),  # 14: stop
    (873.97, 32.93, (1.64, 60.25)),  # 15
    (-75.3, 5.49, (1.51454, 54.69)),
    (-108.45, 12.07, None),
    (-186.6, 5.49, (1.80518, 25.43)),
    (229.47, 5.49, None),
    (-5246.59, 13.72, (1.618, 63.38)),  # 20
    (-98.06, 0.82, None),
    (-260.05, 12.35, (1.618, 63.38)),
    (-109.93, 216.5048, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4029397A/embodiment-2")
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
