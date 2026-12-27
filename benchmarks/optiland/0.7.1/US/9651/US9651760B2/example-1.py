"""US9651760B2/example-1: telephoto lens, 12 elements, 100 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 100 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (400.3424, 6.7438, (1.48749, 70.24)),  # 1
    (-168.2879, 0.3929, None),
    (61.6551, 10.2699, (1.43875, 94.94)),
    (-136.3968, 1.7393, (1.8061, 40.93)),
    (496.9335, 1.4187, None),  # 5
    (46.215, 7.6391, (1.816, 46.62)),
    (30.1158, 8.3276, (1.497, 81.54)),
    (514.9436, 2.29, None),
    (-210.8993, 2.7831, (1.84666, 23.88)),
    (-106.8861, 5.8171, (1.59522, 67.73)),  # 10
    (36.5648, 10.41, None),
    (INF, 1.6665, None),  # 12: stop
    (31.9856, 6.1569, (1.883, 40.76)),
    (21.3768, 8.174, (1.59522, 67.73)),
    (-100.3293, 2.1109, None),  # 15
    (52.742, 4.8045, (1.84666, 23.88)),
    (105.3092, 8.0876, (1.883, 40.76)),
    (16.3508, 8.3325, None),
    (19.7037, 8.3324, (1.48749, 70.24)),
    (41.1981, 12.6433, None),  # 20
    (INF, 1.111, (1.51633, 64.14)),
    (INF, 4.0962, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9651760B2/example-1")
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
