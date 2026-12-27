"""US10401593B2/example-10: camera lens, 9 elements, 16.463 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.463 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.00636, 3.0, (2.00272, 19.32)),  # 1
    (12.49794, 2.8, None),
    (-751.82818, 2.0, (1.5168, 64.2)),
    (12.48453, 5.428, None),
    (25.26094, 4.5, (1.816, 46.62)),  # 5
    (-14.46937, 2.01, (1.51742, 52.43)),
    (-141.14259, 8.0, None),
    (INF, 1.0, None),  # 8: stop
    (10.99825, 3.5, (1.8042, 46.5)),
    (22.37588, 1.3, None),  # 10
    (-218.9808, 1.0, (1.72825, 28.32)),
    (10.27456, 1.8, None),
    (62.9512, 5.21, (1.59522, 67.73)),
    (-8.1, 1.2, (2.00069, 25.46)),
    (-13.2864, 0.1, None),  # 15
    (26.60961, 3.0, (1.881, 40.14)),
    (281.3361, 5.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 7.853, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10401593B2/example-10")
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
