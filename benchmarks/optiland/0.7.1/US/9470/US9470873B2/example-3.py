"""US9470873B2/example-3: camera lens, 15 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.35073, 0.1767, (1.83481, 42.73)),  # 1
    (-50.48717, 0.0069, None),
    (1.57922, 0.0759, (1.497, 81.54)),
    (0.70842, 0.3264, None),
    (-2.36526, 0.0517, (1.84661, 23.78)),  # 5
    (1.19743, 0.2611, None),
    (-2.83837, 0.2854, (1.90366, 31.32)),
    (-1.48586, 0.1845, None),
    (1.39654, 0.2379, (1.90366, 31.32)),
    (16.98863, 0.154, None),  # 10
    (-6.2573, 0.0517, (1.54814, 45.79)),
    (1.98962, 0.1222, None),
    (-1.2922, 0.0666, (1.90366, 31.32)),
    (-3.82381, 0.1108, (1.497, 81.54)),
    (-1.47044, 0.0116, None),  # 15
    (-24.3882, 0.0559, (1.71299, 53.87)),
    (-3.70142, 0.0965, (1.84661, 23.78)),
    (-1.68493, 0.0793, None),
    (INF, 0.2448, None),  # 19: stop
    (2.61375, 0.0992, (1.804, 46.58)),  # 20
    (-10.39642, 0.2038, None),
    (16.96094, 0.0414, (1.62588, 35.7)),
    (1.07771, 0.0673, None),
    (2.93463, 0.3345, (1.497, 81.54)),
    (-0.64905, 0.0621, (1.84661, 23.78)),  # 25
    (-1.49397, 0.3303, None),
    (8.18307, 0.2165, (1.71299, 53.87)),
    (-1.58976, 0.862, None),
    (INF, 0.0793, (1.51633, 64.14)),
    (INF, 0.276, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9470873B2/example-3")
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
