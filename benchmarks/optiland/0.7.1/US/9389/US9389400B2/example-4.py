"""US9389400B2/example-4: camera lens, 23 elements, 51.153 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 51.153 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (188.1309, 2.312, (1.8061, 33.27)),  # 1
    (76.50883, 7.2, (1.497, 81.54)),
    (-3204.67292, 0.262, None),
    (71.91851, 6.2, (1.43875, 94.94)),
    (718.81472, 0.209, None),  # 5
    (63.83157, 5.5, (1.43875, 94.94)),
    (286.1189, 1.199, None),
    (127.11673, 5.51, (1.72047, 34.71)),
    (-52.90722, 1.2, (1.6223, 53.17)),
    (24.99227, 6.501, None),  # 10
    (-273.4511, 1.511, (1.59522, 67.74)),
    (26.07897, 5.501, (1.84661, 23.88)),
    (90.43692, 4.0, None),
    (-28.20939, 1.001, (1.883, 40.76)),
    (-219.42843, 17.079, None),  # 15
    (4368.42118, 3.099, (1.91082, 35.25)),
    (-45.70178, 0.1, None),
    (75.5367, 5.511, (1.497, 81.54)),
    (-37.32451, 1.1, (1.80518, 25.42)),
    (-582.894, 28.994, None),  # 20
    (INF, 1.3, None),  # 21: stop
    (31.57617, 7.001, (1.497, 81.54)),
    (-84.25408, 1.501, None),
    (32.66369, 2.5, (1.65412, 39.68)),
    (452.11337, 1.799, None),  # 25
    (-77.71874, 1.21, (1.90366, 31.31)),
    (23.15115, 5.5, (1.497, 81.54)),
    (-93.31207, 2.001, None),
    (664.84163, 4.161, (1.80518, 25.42)),
    (-28.96139, 1.201, (1.58313, 59.37)),  # 30
    (23.87736, 3.2, None),
    (-37.84433, 0.899, (1.801, 34.97)),
    (66.37072, 2.215, None),
    (45.41616, 8.001, (1.80518, 25.42)),
    (-36.36637, 1.453, None),  # 35
    (44.07982, 7.31, (1.48749, 70.24)),
    (-23.31946, 1.2, (1.80518, 25.42)),
    (-147.09849, 2.999, None),
    (-27.43891, 1.2, (1.91082, 35.25)),
    (-35.75126, 22.213, None),  # 40
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 2.000115, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9389400B2/example-4")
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
