"""US9759899B2/example-6: camera lens, 17 elements, 8.204 mm, f/1.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 8.204 / 1.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.78578, 1.6, (2.001, 25.46)),  # 1
    (44.16568, 8.5055, (1.595, 67.73)),
    (-374.90329, 0.01, None),
    (41.66598, 5.4766, (1.497, 81.61)),
    (127.40187, 0.864, None),  # 5
    (INF, 0.8, (2.001, 29.13)),
    (16.76586, 4.0537, None),
    (-62.75571, 0.81, (1.613, 44.27)),
    (19.07213, 4.069, (2.104, 17.02)),
    (-1633.98156, 0.7997, None),  # 10
    (-58.44333, 0.7501, (2.104, 17.02)),
    (-2500.0166, 32.642, None),
    (-24.82363, 0.7598, (1.541, 47.2)),
    (49.06199, 1.5009, (2.003, 19.32)),
    (103.63139, 5.9, None),  # 15
    (-103.24697, 3.0136, (1.9, 37.37)),
    (-23.39051, 1.0, None),
    (INF, 2.5, None),  # 18: stop
    (25.00011, 2.7961, (1.497, 81.61)),
    (92.66328, 0.1, None),  # 20
    (19.11537, 5.0002, (1.538, 74.7)),
    (-65.61967, 0.9538, None),
    (-26.00553, 1.0, (1.923, 18.9)),
    (105.48496, 7.5, None),
    (-112.30593, 2.956, (2.003, 19.32)),  # 25
    (-23.19193, 0.1, None),
    (INF, 1.0, (1.752, 25.05)),
    (13.88894, 2.5, None),
    (43.21276, 2.4998, (1.697, 55.53)),
    (-43.21276, 0.1, None),  # 30
    (17.79289, 2.5313, (1.497, 81.61)),
    (INF, 0.0, None),
    (INF, 4.0, (1.516, 64.05)),
    (INF, 9.983334, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9759899B2/example-6")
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
