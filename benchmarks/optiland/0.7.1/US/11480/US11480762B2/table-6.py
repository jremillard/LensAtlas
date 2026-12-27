"""US11480762B2/table-6: camera lens, 8 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-56.847, 2.0, (1.73608, 42.4)),  # 1
    (33.615, 9.84, None),
    (-179.533, 4.0, (1.73608, 42.4)),
    (-41.925, 1.66, None),
    (32.476, 7.0, (1.82807, 30)),  # 5
    (-137.793, 0.5, None),
    (19.667, 6.26, (1.73608, 42.4)),
    (375.032, 3.0, (1.8843, 20.4)),
    (16.055, 3.33, None),
    (INF, 2.04, None),  # 10: stop
    (-29.993, 2.0, (1.8843, 20.4)),
    (25.595, 1.85, None),
    (75.691, 5.0, (1.73608, 42.4)),
    (-25.1, 1.0, None),
    (24.862, 5.0, (1.73608, 42.4)),  # 15
    (-262.584, 12.5, None),
    (INF, 1.0, (1.45175, 23.6)),
    (INF, 2.5, None),
    (INF, 0.5, (1.45175, 23.6)),
    (INF, 2.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480762B2/table-6")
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
