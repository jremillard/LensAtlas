"""US7408719B2/example-3: telephoto lens, 11 elements, 152 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 152 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (205.554, 9.12, (1.48749, 70.23)),  # 1
    (-672.762, 0.2, None),
    (84.508, 10.53, (1.497, 81.54)),
    (367.236, 3.2, None),
    (-541.763, 4.46, (1.7847, 26.29)),  # 5
    (91.865, 6.62, None),
    (88.062, 11.7, (1.43875, 94.93)),
    (-235.972, 1.2, None),
    (71.162, 12.17, (1.78472, 25.68)),
    (-189.493, 3.97, (1.744, 44.78)),  # 10
    (62.734, 29.6899, None),
    (INF, 1.5, None),  # 12: stop
    (35.645, 8.5, (1.6228, 57.05)),
    (664.086, 5.19, (1.71736, 29.52)),
    (29.582, 3.09, None),  # 15
    (52.802, 4.18, (1.80518, 25.42)),
    (140.386, 2.68, None),
    (INF, 2.5, (1.60342, 38.03)),
    (37.142, 10.51, None),
    (95.572, 4.2, (1.788, 47.37)),  # 20
    (-653.223, 37.47, None),
    (INF, 0.62, (1.51633, 64.14)),
    (INF, 1.21, None),
    (INF, 3.25, (1.54771, 62.84)),
    (INF, 0.15, None),  # 25
    (INF, 0.76, (1.5231, 54.49)),
    (INF, 1.06, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7408719B2/example-3")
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
