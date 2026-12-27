"""US7158320B2/embodiment-2: wide-angle lens, 11 elements, 20.5 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 20.5 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.585, 2.0, (1.58913, 61.2)),  # 1
    (20.744, 6.87, None),
    (54.273, 2.0, (1.559625, 61.2)),
    (23.026, 6.05, None),
    (87.546, 9.03, (1.58913, 61.2)),  # 5
    (-62.508, 1.5, None),
    (22.69, 1.05, (1.772499, 49.6)),
    (10.276, 3.86, None),
    (46.75, 7.14, (1.805177, 25.4)),
    (-1963.864, 0.1, None),  # 10
    (59.12, 9.06, (1.51633, 64.2)),
    (-15.275, 0.5, None),
    (INF, 5.6, None),  # 13: stop
    (-27.617, 1.9, (1.6727, 32.1)),
    (31.694, 0.8, None),  # 15
    (-204.218, 1.7, (1.805177, 25.4)),
    (-67.77, 0.1, (1.72934, 11.51)),
    (-296.207, 3.3, (1.48749, 70.2)),
    (-16.237, 0.1, None),
    (-127.852, 3.06, (1.772499, 49.6)),  # 20
    (-33.513, 35.380183, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7158320B2/embodiment-2")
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
