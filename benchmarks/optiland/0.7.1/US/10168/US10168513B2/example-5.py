"""US10168513B2/example-5: camera lens, 20 elements, 18.485 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 18.485 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.01482, 2.3, (2.001, 29.13)),  # 1
    (34.25815, 13.114, None),
    (-152.86228, 2.199, (1.90043, 37.37)),
    (102.27104, 4.189, None),
    (61.27633, 3.754, (1.75089, 25.13)),  # 5
    (86.86483, 15.742, None),
    (-392.22913, 3.708, (1.59282, 68.62)),
    (-111.87408, 6.82, None),
    (118.61091, 2.2, (1.76223, 27.92)),
    (56.30436, 13.319, (1.51111, 79.17)),  # 10
    (-68.33072, 0.121, None),
    (61.84838, 3.476, (1.883, 40.76)),
    (118.22863, 1.125, None),
    (52.84953, 4.029, (1.59282, 68.62)),
    (293.38233, 0.668, None),  # 15
    (81.06942, 1.201, (1.9, 31.88)),
    (22.16046, 6.204, None),
    (-41.6334, 1.2, (1.59282, 68.62)),
    (58.23181, 0.121, None),
    (40.04869, 4.256, (1.9, 25.03)),  # 20
    (-57.89196, 1.701, None),
    (-34.29561, 2.0, (1.79228, 42.51)),
    (447.37689, 31.038, None),
    (80.85851, 1.051, (1.9, 38)),
    (28.27674, 6.063, (1.43875, 94.66)),  # 25
    (-139.22704, 0.151, None),
    (42.31198, 3.176, (1.9, 34.85)),
    (159.876, 17.177, None),
    (INF, 2.0, None),  # 29: stop
    (58.12158, 2.56, (1.89999, 38)),  # 30
    (431.24761, 10.496, None),
    (73.64056, 1.101, (1.77901, 28.87)),
    (23.30934, 6.919, (1.497, 81.54)),
    (-52.50435, 6.349, None),
    (44.65602, 10.01, (1.497, 81.54)),  # 35
    (-20.75262, 3.0, (1.99162, 29.77)),
    (106.07495, 23.521, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168513B2/example-5")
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
