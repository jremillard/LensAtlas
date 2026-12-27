"""US9513463B2/embodiment-1: camera lens, 4 elements, 1.53 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.53 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.443, 0.475, (1.545, 56.1)),  # 1: stop
    (-1.339, 0.03, None),
    (16.227, 0.2, (1.64, 23.2)),
    (1.366, 0.157, None),
    (-1.844, 0.448, (1.545, 56.1)),  # 5
    (-0.766, 0.03, None),
    (0.755, 0.332, (1.545, 56.1)),
    (0.459, 0.228, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.292, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9513463B2/embodiment-1")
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
