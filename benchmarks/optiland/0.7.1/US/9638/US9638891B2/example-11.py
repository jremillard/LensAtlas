"""US9638891B2/example-11: camera lens, 8 elements, 16.01 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.01 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.99034, 2.889, (1.51633, 64.14)),  # 1
    (-70.40163, 0.1, None),
    (9.10129, 2.887, (1.48749, 70.24)),
    (5.57591, 4.987, None),
    (-7.86608, 1.641, (1.52249, 59.83)),  # 5
    (16.37244, 0.684, None),
    (-39.08281, 2.149, (1.7725, 49.6)),
    (-11.27359, 1.5, None),
    (INF, 2.039, None),  # 9: stop
    (-169.96861, 3.168, (1.618, 63.33)),  # 10
    (-7.29744, 3.556, (1.84666, 23.78)),
    (-10.95722, 0.1, None),
    (17.59721, 0.989, (1.72825, 28.46)),
    (10.45205, 3.045, (1.48749, 70.24)),
    (-93.42985, 5.0, None),  # 15
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 10.794, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638891B2/example-11")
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
