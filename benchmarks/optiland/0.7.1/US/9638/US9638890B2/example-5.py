"""US9638890B2/example-5: wide-angle lens, 10 elements, 4.096 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 4.096 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.08156, 2.504, (1.51633, 64.14)),  # 1
    (149.89535, 0.122, None),
    (16.89654, 1.82, (1.80518, 25.42)),
    (5.58217, 3.206, None),
    (-149.51251, 0.8, (1.62041, 60.29)),  # 5
    (6.55509, 4.179, None),
    (40.75878, 5.01, (1.48749, 70.24)),
    (9.37897, 4.5, (1.8061, 33.27)),
    (-25.05255, 3.179, None),
    (INF, 1.474, None),  # 10: stop
    (72.98676, 3.968, (1.48749, 70.24)),
    (-5.7642, 0.8, (1.84666, 23.78)),
    (-14.45572, 0.2, None),
    (19.07047, 2.805, (1.71299, 53.87)),
    (-26.89149, 0.1, None),  # 15
    (12.02229, 0.872, (1.90366, 31.31)),
    (6.0789, 2.796, (1.497, 81.54)),
    (-48.38604, 5.0, None),
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.1, None),  # 20
    (INF, 0.4, (1.51633, 64.14)),
    (INF, 2.339, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638890B2/example-5")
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
