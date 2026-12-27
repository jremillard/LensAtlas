"""US9122038B2/example-1: camera lens, 13 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.45973, 0.17797, (1.7725, 49.6)),  # 1
    (INF, 0.01285, None),
    (1.45911, 0.0534, (1.48749, 70.23)),
    (0.67242, 0.31686, None),
    (-2.05344, 0.04272, (1.48749, 70.23)),  # 5
    (1.1273, 0.0493, None),
    (2.08154, 0.04201, (1.497, 81.54)),
    (0.86093, 0.23362, None),
    (1.39206, 0.22035, (1.71299, 53.87)),
    (-1.49344, 0.04043, (1.59551, 39.24)),  # 10
    (-3.39189, 0.01142, None),
    (1.29707, 0.51398, (1.71299, 53.87)),
    (-0.84547, 0.03881, (1.60342, 38.03)),
    (0.91039, 0.17561, None),
    (INF, 0.34041, None),  # 15: stop
    (INF, 0.0257, None),
    (-3.29669, 0.07819, (1.71299, 53.87)),
    (-1.09596, 0.05247, None),
    (-0.57148, 0.03616, (1.58144, 40.75)),
    (2.07628, 0.25556, (1.497, 81.54)),  # 20
    (-0.70628, 0.00714, None),
    (-10.54116, 0.07419, (1.59522, 67.74)),
    (-2.36613, 0.00714, None),
    (1.54967, 0.14214, (1.62041, 60.29)),
    (-7.75941, 0.91259, None),  # 25
    (INF, 0.10851, (1.5168, 64.2)),
    (INF, 0.05714, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9122038B2/example-1")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
