"""US9638891B2/example-9: camera lens, 8 elements, 12.028 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 12.028 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (150.0081, 2.226, (1.51633, 64.14)),  # 1
    (-38.26794, 0.1, None),
    (9.38414, 2.407, (1.48749, 70.24)),
    (6.04768, 5.273, None),
    (-7.60796, 1.627, (1.52249, 59.83)),  # 5
    (15.17737, 0.53, None),
    (INF, 4.091, (1.71299, 53.87)),
    (-13.99347, 1.598, None),
    (INF, 1.5, None),  # 9: stop
    (56.21376, 3.459, (1.71299, 53.87)),  # 10
    (-8.48644, 3.958, (1.8061, 33.27)),
    (-14.38181, 0.1, None),
    (15.57228, 2.704, (1.80518, 25.42)),
    (8.06891, 4.5, (1.497, 81.54)),
    (-78.75171, 5.0, None),  # 15
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 7.122, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638891B2/example-9")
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
