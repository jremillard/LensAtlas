"""US9638891B2/example-3: camera lens, 8 elements, 12.03 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 12.03 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.73263, 3.24, (1.5168, 64.2)),  # 1
    (-51.73263, 0.29, None),
    (10.59107, 2.38, (1.48749, 70.24)),
    (6.08406, 5.73, None),
    (-7.03789, 0.94, (1.52249, 59.83)),  # 5
    (22.21004, 0.61, None),
    (INF, 5.2, (1.71299, 53.87)),
    (-12.4897, 1.51, None),
    (INF, 1.83, None),  # 9: stop
    (228.26091, 4.13, (1.71299, 53.87)),  # 10
    (-10.765, 2.69, (1.80518, 25.42)),
    (-15.9808, 0.13, None),
    (13.8191, 2.27, (1.84666, 23.78)),
    (8.472, 5.0, (1.497, 81.54)),
    (-131.46999, 10.75, None),  # 15
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 1.004, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638891B2/example-3")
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
