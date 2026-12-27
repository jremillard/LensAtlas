"""US10274709B2/example-2: camera lens, 14 elements, 116.376 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 116.376 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (79.42973, 4.875, (1.48749, 70.24)),  # 1
    (-298.93495, 0.15, None),
    (43.41839, 6.497, (1.497, 81.54)),
    (-173.72597, 1.3, (1.834, 37.34)),
    (39.06282, 0.611, None),  # 5
    (47.72468, 4.125, (1.83481, 42.72)),
    (6463.72415, 3.083, None),
    (-168.71659, 1.3, (1.83481, 42.72)),
    (32.58873, 4.238, None),
    (-87.82021, 1.31, (1.72047, 34.71)),  # 10
    (32.07308, 5.5, (2.0509, 26.94)),
    (-162.87433, 20.468, None),
    (INF, 2.0, None),  # 13: stop
    (100.10881, 6.3, (1.497, 81.54)),
    (-36.89167, 1.3, (1.79952, 42.22)),  # 15
    (-66.08724, 24.493, None),
    (-114.07498, 2.724, (1.673, 38.15)),
    (-49.80311, 1.5, None),
    (160.27256, 4.544, (1.497, 81.54)),
    (-43.82194, 1.3, (1.69895, 30.13)),  # 20
    (-146.95847, 27.749, None),
    (-48.96668, 1.31, (1.816, 46.62)),
    (35.07179, 6.25, (1.834, 37.16)),
    (-821.51397, 35.828, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.024, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274709B2/example-2")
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
