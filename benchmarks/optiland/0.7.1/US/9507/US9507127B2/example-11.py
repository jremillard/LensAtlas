"""US9507127B2/example-11: camera lens, 7 elements, 4.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.5001, 0.8169, (1.755, 52.3)),  # 1
    (3.7724, 1.5, None),
    (15.2531, 2.1998, (1.883, 40.8)),
    (-39.228, 0.2497, None),
    (8.5962, 2.0854, (1.618, 63.3)),  # 5
    (-34.8086, 0.2, None),
    (INF, 0.7498, None),  # 7: stop
    (-80.2577, 0.8876, (1.9229, 18.9)),
    (8.581, 0.5, None),
    (-101.4073, 2.5995, (1.9037, 31.3)),  # 10
    (-6.9601, 0.1072, None),
    (5.766, 3.0003, (1.618, 63.3)),
    (-11.2633, 1.2264, None),
    (-6.8653, 0.8503, (1.9591, 17.5)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.57427, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-11")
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
