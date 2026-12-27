"""US9759899B2/example-2: camera lens, 17 elements, 8.179 mm, f/1.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 8.179 / 1.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.4221, 1.6, (2.001, 25.46)),  # 1
    (43.8804, 8.5716, (1.595, 67.73)),
    (-368.22272, 0.01, None),
    (41.66604, 5.4915, (1.497, 81.61)),
    (127.26898, 0.893, None),  # 5
    (INF, 0.8, (2.001, 29.13)),
    (16.66657, 3.9715, None),
    (-63.79459, 0.81, (1.613, 44.27)),
    (18.79434, 4.0947, (2.104, 17.02)),
    (-8212.2894, 0.7811, None),  # 10
    (-59.19801, 0.7501, (2.104, 17.02)),
    (INF, 32.711, None),
    (-24.03893, 0.7598, (1.541, 47.2)),
    (39.44163, 1.6081, (2.003, 19.32)),
    (77.6292, 5.367, None),  # 15
    (-73.78138, 3.0345, (1.9, 37.37)),
    (-21.85199, 1.0, None),
    (INF, 2.5, None),  # 18: stop
    (25.00013, 2.8262, (1.497, 81.61)),
    (100.87587, 0.1, None),  # 20
    (17.77167, 5.0002, (1.538, 74.7)),
    (-80.59193, 1.0156, None),
    (-26.70579, 1.0, (1.923, 18.9)),
    (83.67249, 7.5002, None),
    (-137.73186, 3.0774, (2.003, 19.32)),  # 25
    (-23.4714, 0.1, None),
    (INF, 1.0, (1.752, 25.05)),
    (13.88882, 2.0439, None),
    (42.90561, 2.5002, (1.697, 55.53)),
    (-42.90628, 0.1, None),  # 30
    (18.25938, 3.1505, (1.497, 81.61)),
    (INF, 0.0, None),
    (INF, 4.0, (1.516, 64.05)),
    (INF, 10.077222, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9759899B2/example-2")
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
