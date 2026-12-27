"""US12591124B2/example-5: camera lens, 7 elements, 200 mm. Optiland 0.7.1.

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
    (231.728, 10.0, (1.456, 91.36)),
    (-87.077, 4.0, (1.6228, 57.1)),
    (463.433, 4.35, None),
    (530.86, 5.0, (1.5168, 64.14)),  # 5
    (72.31, 11.0, (1.4978, 82.57)),
    (-231.728, 93.0, None),
    (153.222, 10.0, (1.6477, 33.73)),
    (-273.21, 20.0, None),
    (66.741, 18.0, (1.5891, 61.22)),  # 10
    (-201.935, 17.0, (1.738, 32.33)),
    (38.634, 80.39, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591124B2/example-5")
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
