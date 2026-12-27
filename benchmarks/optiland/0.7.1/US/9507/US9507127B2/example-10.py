"""US9507127B2/example-10: camera lens, 7 elements, 5.07 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.07 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-20.8811, 0.7999, (1.5891, 61.1)),  # 1
    (5.0328, 1.4999, None),
    (76.2125, 2.1998, (1.9229, 18.9)),
    (-15.7371, 0.2496, None),
    (5.5323, 2.1999, (1.618, 63.3)),  # 5
    (-13.2582, 0.2, None),
    (INF, 0.7001, None),  # 7: stop
    (-6.6598, 0.7999, (1.9229, 18.9)),
    (8.7959, 0.5, None),
    (INF, 2.5995, (1.9037, 31.3)),  # 10
    (-5.992, 0.1072, None),
    (6.3803, 3.0002, (1.618, 63.3)),
    (-20.8543, 0.8502, None),
    (-11.9979, 0.8502, (1.7847, 26.3)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.96081, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-10")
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
