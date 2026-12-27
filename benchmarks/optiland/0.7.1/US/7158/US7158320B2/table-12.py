"""US7158320B2/table-12: wide-angle lens, 10 elements, 20.48 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 20.48 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.269, 2.0, (1.58913, 61.2)),  # 1
    (20.119, 6.87, None),
    (48.531, 2.0, (1.559625, 61.2)),
    (19.727, 6.05, None),
    (89.373, 9.03, (1.58913, 61.2)),  # 5
    (-61.508, 1.5, None),
    (24.467, 1.05, (1.772499, 49.6)),
    (9.621, 3.86, None),
    (37.997, 4.55, (1.805177, 25.4)),
    (609.94, 0.1, None),  # 10
    (49.94, 9.34, (1.51633, 64.2)),
    (-13.87, 0.5, None),
    (INF, 5.6, None),  # 13: stop
    (-27.617, 1.9, (1.6727, 32.1)),
    (31.694, 0.61, None),  # 15
    (2706.86, 1.0, (1.805177, 25.4)),
    (43.627, 3.58, (1.48749, 70.2)),
    (-19.991, 0.1, None),
    (-96.27, 3.06, (1.772499, 46.9)),
    (-23.12, 35.88, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7158320B2/table-12")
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
