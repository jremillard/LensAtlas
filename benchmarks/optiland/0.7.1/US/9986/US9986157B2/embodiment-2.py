"""US9986157B2/embodiment-2: camera lens, 6 elements, 6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.98, 1.55, (1.6204, 60.3)),  # 1
    (4.91, 2.44, None),
    (-12.59, 2.21, (1.7519, 31)),
    (-8.87, 4.28, None),
    (5.21, 1.97, (1.6204, 60.3)),  # 5
    (-12.14, 0.73, None),
    (INF, 0.56, None),  # 7: stop
    (-5.12, 1.47, (1.7552, 27.6)),
    (7.04, 0.26, None),
    (-35.76, 1.45, (1.7138, 47.4)),  # 10
    (-5.95, 0.1, None),
    (13.86, 1.55, (1.6353, 57.5)),
    (-12.17, 2.37, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 3.0, None),  # 15
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.15, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9986157B2/embodiment-2")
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
