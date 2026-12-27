"""US9638891B2/example-6: camera lens, 8 elements, 12.014 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 12.014 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.12632, 2.652, (1.51633, 64.14)),  # 1
    (-56.12632, 0.964, None),
    (10.31403, 2.449, (1.48749, 70.24)),
    (6.20898, 5.779, None),
    (-7.32792, 0.924, (1.52249, 59.83)),  # 5
    (15.27726, 0.84, None),
    (INF, 4.081, (1.71299, 53.87)),
    (-12.55029, 1.5, None),
    (INF, 1.675, None),  # 9: stop
    (89.28003, 3.769, (1.71299, 53.87)),  # 10
    (-10.11136, 2.728, (1.84666, 23.78)),
    (-14.52566, 0.1, None),
    (15.55263, 3.474, (1.80518, 25.42)),
    (7.97565, 4.92, (1.497, 81.54)),
    (-55.44826, 10.0, None),  # 15
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.896, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638891B2/example-6")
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
