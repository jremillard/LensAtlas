"""US9195029B2/table-30: camera lens, 6 elements, 5.183 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.183 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (2.8129, 0.582, (1.547, 56.1)),
    (-100.0, 0.112, None),
    (9.0359, 0.526, (1.547, 56.1)),
    (-3.8048, 0.1, None),  # 5
    (-4.5721, 0.736, (1.62, 25.6)),
    (6.8279, 0.518, None),
    (-1.9263, 0.777, (1.547, 56.1)),
    (-1.5686, 0.119, None),
    (-1.9306, 0.52, (1.547, 56.1)),  # 10
    (-2.7908, 0.395, None),
    (2.1374, 0.8, (1.547, 56.1)),
    (1.4874, 0.556, None),
    (INF, 0.3, (1.519, 64.2)),
    (INF, 0.548, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195029B2/table-30")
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
