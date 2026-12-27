"""US10620398B2/example-7: telephoto lens, 18 elements, 87.42 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 87.42 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (-223.2691, 1.81, (2.001, 29.13)),  # 1
    (194.77789, 7.0, (1.58913, 61.13)),
    (-85.96819, 0.2, None),
    (250.28882, 3.366, (1.59522, 67.73)),
    (-180.24201, 0.2, None),  # 5
    (62.1245, 3.592, (1.72916, 54.68)),
    (276.349, 4.634, None),
    (-139.23971, 2.51, (1.92286, 18.9)),
    (-76.31727, 1.35, (1.58313, 59.37)),
    (50.5352, 27.256, None),  # 10
    (INF, 33.344, None),  # 11: stop
    (40.70658, 4.534, (1.43875, 94.66)),
    (-210.88503, 0.1, None),
    (47.05501, 1.09, (1.7495, 35.33)),
    (21.36234, 4.64, (1.497, 81.54)),  # 15
    (-654.93715, 2.2, None),
    (-29.98759, 1.01, (1.92286, 18.9)),
    (-44.49849, 3.4, (1.6968, 55.53)),
    (-29.92767, 2.5, None),
    (100.62261, 1.03, (1.717, 47.93)),  # 20
    (15.625, 3.1, (2.00069, 25.46)),
    (23.02461, 3.5, None),
    (-233.50476, 1.5, (1.65844, 50.88)),
    (61.8441, 4.0, None),
    (-38.53493, 1.09, (1.79952, 42.22)),  # 25
    (162.34147, 5.0, (2.001, 29.13)),
    (-45.67021, 0.1, None),
    (54.54459, 5.0, (1.755, 52.32)),
    (-45.02371, 4.0, None),
    (-31.38342, 1.15, (1.92286, 18.9)),  # 30
    (-53.47173, 28.881, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10620398B2/example-7")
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
