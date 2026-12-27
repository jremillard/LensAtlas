"""US7075735B2/table-1: camera lens, 7 elements, 5 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 5 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.993, 2.0, (1.72916, 54.68)),  # 1
    (15.223, 4.0, None),
    (INF, 2.26, (1.7725, 49.6)),
    (22.203, 1.1, None),
    (31.402, 3.0, (1.78472, 25.68)),  # 5
    (358.141, 17.0, None),
    (INF, 49.76, None),
    (INF, 8.24, None),  # 8: stop
    (18.41, 3.13, (1.7725, 49.6)),
    (-116.92, 0.1, None),  # 10
    (11.528, 2.7, (1.72916, 54.68)),
    (31.126, 1.0, None),
    (INF, 1.5, (1.84666, 23.78)),
    (9.136, 3.14, None),
    (13.443, 2.38, (1.51633, 64.14)),  # 15
    (-193.123, 11.7, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7075735B2/table-1")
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
