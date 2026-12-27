"""US7295381B2/example-3: camera lens, 7 elements, 5.66 mm, f/3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.66 / 3.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (-20.461, 0.7, (1.518229, 58.9)),  # 1
    (7.144, 0.74, None),
    (7.509, 1.8, (1.84666, 23.9)),
    (10.165, 21.26, None),
    (INF, 0.12, None),  # 5: stop
    (28.847, 1.4, (1.882997, 40.8)),
    (-62.667, 0.1, None),
    (6.434, 2.15, (1.701536, 41.2)),
    (-15.43, 2.0, (1.805181, 25.4)),
    (5.071, 2.76, None),  # 10
    (12.388, 1.2, (1.834807, 42.7)),
    (713.961, 3.95, None),
    (16.885, 1.5, (1.51633, 64.1)),
    (-38.334, 3.49, None),
    (INF, 1.3, (1.51633, 64.1)),  # 15
    (INF, 0.588182, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7295381B2/example-3")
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
