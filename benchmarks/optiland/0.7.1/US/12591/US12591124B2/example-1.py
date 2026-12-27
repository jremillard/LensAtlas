"""US12591124B2/example-1: camera lens, 6 elements, 200 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 170.0, None),  # 1: stop
    (143.588, 8.8, (1.456, 91.36)),
    (-94.993, 4.0, (1.5638, 60.71)),
    (89.827, 7.6, (1.456, 91.36)),
    (-309.677, 114.1, None),  # 5
    (116.697, 8.5, (1.6477, 33.73)),
    (-363.426, 21.0, None),
    (56.818, 9.3, (1.5725, 57.3)),
    (-208.394, 15.2, (1.738, 32.33)),
    (33.862, 67.04, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591124B2/example-1")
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
