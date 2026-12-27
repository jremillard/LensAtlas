"""US9638891B2/example-7: camera lens, 8 elements, 12.011 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 12.011 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.86069, 3.992, (1.51633, 64.14)),  # 1
    (-63.52624, 0.17, None),
    (11.17338, 2.019, (1.48749, 70.24)),
    (5.94715, 4.871, None),
    (-7.47127, 2.475, (1.52249, 59.83)),  # 5
    (15.29695, 0.839, None),
    (INF, 3.534, (1.71299, 53.87)),
    (-13.04438, 1.503, None),
    (INF, 2.252, None),  # 9: stop
    (85.81249, 3.709, (1.62041, 60.29)),  # 10
    (-9.45564, 3.0, (1.82992, 23.68)),
    (-13.2544, 0.1, None),
    (15.793, 3.08, (1.71686, 29.42)),
    (7.87119, 3.714, (1.497, 81.54)),
    (-62.13155, 11.87, None),  # 15
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.893, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638891B2/example-7")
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
