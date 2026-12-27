"""US9423596B2/example-3: camera lens, 19 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.7506, 0.31, (1.7725, 49.6)),  # 1
    (10.2386, 0.02, None),
    (1.8527, 0.07, (1.618, 63.33)),
    (1.0431, 0.54, None),
    (6.0226, 0.07, (1.84661, 23.78)),  # 5
    (1.0148, 0.36, None),
    (7.6122, 0.12, (1.48749, 70.23)),
    (2.1337, 0.67, None),
    (7.9118, 0.46, (1.90366, 31.32)),
    (-0.9529, 0.0, (1.56002, 37.65)),  # 10
    (-0.9529, 0.07, (1.84661, 23.78)),
    (-4.0727, 0.16, None),
    (-2.1202, 0.05, (1.62041, 60.29)),
    (32.6064, 0.0, (1.56002, 37.65)),
    (32.6064, 0.17, (1.84661, 23.78)),  # 15
    (-2.1682, 0.43, None),
    (1.249, 0.12, (1.51823, 58.9)),
    (1.8697, 0.22, None),
    (INF, 0.27, None),  # 19: stop
    (2.4552, 0.13, (1.51742, 52.43)),  # 20
    (1.4662, 0.25, None),
    (2.7258, 0.08, (1.80518, 25.42)),
    (1.167, 0.0, (1.56002, 37.65)),
    (1.167, 0.22, (1.497, 81.54)),
    (-4.7751, 0.01, None),  # 25
    (8.57, 0.27, (1.497, 81.54)),
    (-0.9612, 0.0, (1.56002, 37.65)),
    (-0.9612, 0.07, (1.84661, 23.78)),
    (-3.0297, 0.31, None),
    (9.064, 0.21, (1.7495, 35.28)),  # 30
    (-2.4861, 1.02, None),
    (INF, 0.11, (1.51633, 64.14)),
    (INF, 0.48, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423596B2/example-3")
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
