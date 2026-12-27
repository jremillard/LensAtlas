"""US9507127B2/example-9: camera lens, 7 elements, 5.06 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.06 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-18.8092, 0.8001, (1.5891, 61.1)),  # 1
    (4.5276, 1.4999, None),
    (20.9792, 2.1998, (1.9037, 31.3)),
    (-14.4218, 0.2496, None),
    (8.8946, 2.4999, (1.618, 63.3)),  # 5
    (-14.9806, 0.2, None),
    (INF, 0.7, None),  # 7: stop
    (-12.0425, 0.7999, (1.9229, 18.9)),
    (9.1585, 0.5, None),
    (-60.0, 2.3999, (1.9037, 31.3)),  # 10
    (-6.6846, 0.1072, None),
    (6.1427, 3.0003, (1.618, 63.3)),
    (-8.9981, 0.8502, None),
    (-6.9016, 0.8502, (1.7847, 26.3)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.89703, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-9")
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
