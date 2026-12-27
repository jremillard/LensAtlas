"""US8427765B2/embodiment-2: camera lens, 5 elements, 31.01 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 31.01 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.08, 3.25, (1.6968, 55.5)),  # 1
    (35.0, 0.33, None),
    (12.0, 1.98, (1.76182, 26.6)),
    (8.68, 5.0, None),
    (INF, 5.07, None),  # 5: stop
    (-8.53, 0.9, (1.84666, 23.8)),
    (-39.37, 0.21, None),
    (-29.5, 3.24, (1.883, 40.8)),
    (-11.69, 0.33, None),
    (147.5, 3.46, (1.883, 40.8)),  # 10
    (-28.86, 21.58, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427765B2/embodiment-2")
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
