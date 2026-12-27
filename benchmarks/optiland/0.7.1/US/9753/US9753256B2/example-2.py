"""US9753256B2/example-2: camera lens, 6 elements, 9.32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.7495, 1.3, (1.5891, 61.1)),  # 1
    (6.3224, 1.70175, None),
    (-259.9001, 2.30075, (1.618, 63.3)),
    (-12.5331, 0.1, None),
    (5.639, 2.5, (1.883, 40.8)),  # 5
    (10.9906, 0.76316, None),
    (INF, 0.2951, None),  # 7: stop
    (-41.188, 0.80359, (1.9229, 18.9)),
    (5.8918, 0.80239, None),
    (-12.1077, 2.5, (1.883, 40.8)),  # 10
    (-6.6584, 0.10064, None),
    (8.0472, 2.30312, (1.618, 63.3)),
    (-60.0, 5.0, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.16109, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-2")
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
