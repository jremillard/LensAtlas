"""US11994745B2/table-10: camera lens, 9 elements, 50 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 50 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.968, 2.938, (1.8081, 22.76)),  # 1
    (38.031, 0.1, None),
    (18.456, 6.8, (1.5503, 75.5)),
    (-160.456, 0.997, None),
    (-137.028, 1.012, (1.5174, 52.15)),  # 5
    (12.474, 4.895, None),
    (INF, 4.0, None),  # 7: stop
    (-20.053, 1.612, (1.8548, 24.8)),
    (24.745, 5.303, (1.5503, 75.5)),
    (-39.489, 0.1, None),  # 10
    (91.863, 3.638, (1.881, 40.14)),
    (-42.288, 0.1, None),
    (18.442, 5.408, (1.5503, 75.5)),
    (-370.245, 3.968, (1.5174, 52.2)),
    (15.088, 6.342, None),  # 15
    (61.068, 2.363, (1.9459, 17.98)),
    (-250.02, 23.29, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11994745B2/table-10")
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
