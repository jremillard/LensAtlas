"""US9759899B2/example-4: camera lens, 17 elements, 8.192 mm, f/1.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 8.192 / 1.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.0447, 1.6, (2.001, 25.46)),  # 1
    (44.29933, 8.5032, (1.595, 67.73)),
    (-363.08409, 0.01, None),
    (41.66604, 5.4632, (1.497, 81.61)),
    (126.07701, 0.876, None),  # 5
    (INF, 0.8, (2.001, 29.13)),
    (16.76532, 3.9754, None),
    (-62.07528, 0.81, (1.613, 44.27)),
    (19.01145, 4.1153, (2.104, 17.02)),
    (-722.88695, 0.758, None),  # 10
    (-56.58417, 0.7501, (2.104, 17.02)),
    (INF, 32.881, None),
    (-24.90855, 0.7598, (1.541, 47.2)),
    (48.20901, 1.5227, (2.003, 19.32)),
    (102.90267, 5.715, None),  # 15
    (-107.26944, 3.0242, (1.9, 37.37)),
    (-23.53818, 1.0, None),
    (INF, 2.5, None),  # 18: stop
    (24.99978, 2.7611, (1.497, 81.61)),
    (94.51535, 0.1, None),  # 20
    (19.15389, 5.0002, (1.538, 74.7)),
    (-65.4212, 0.9017, None),
    (-26.26519, 1.0, (1.923, 18.9)),
    (102.76606, 7.5002, None),
    (-119.52074, 2.9597, (2.003, 19.32)),  # 25
    (-23.43544, 0.1, None),
    (INF, 1.0, (1.752, 25.05)),
    (13.88888, 2.5002, None),
    (43.76694, 2.4998, (1.697, 55.53)),
    (-43.76764, 0.1, None),  # 30
    (17.65765, 2.574, (1.497, 81.61)),
    (INF, 0.0, None),
    (INF, 4.0, (1.516, 64.05)),
    (INF, 9.974403, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9759899B2/example-4")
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
