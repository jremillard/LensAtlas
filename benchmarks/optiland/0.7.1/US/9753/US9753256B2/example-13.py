"""US9753256B2/example-13: camera lens, 6 elements, 9.65 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.65 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.842, 1.49998, (1.5891, 61.1)),  # 1
    (6.5174, 1.5, None),
    (-48.2171, 2.50001, (1.618, 63.3)),
    (-12.4938, 0.1, None),
    (6.167, 2.99999, (1.8348, 42.7)),  # 5
    (11.9971, 0.89995, None),
    (INF, 0.5, None),  # 7: stop
    (-11.535, 0.70004, (1.9229, 18.9)),
    (8.822, 0.58372, None),
    (INF, 2.49999, (1.883, 40.8)),  # 10
    (-6.8968, 0.10003, None),
    (11.0561, 2.20004, (1.618, 63.3)),
    (INF, 4.8, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.45232, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-13")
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
