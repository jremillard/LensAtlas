"""US8233223B2/table-2: telephoto lens, 13 elements, 292 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 292 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (112.64, 20.26, (1.497, 81.6)),  # 1
    (-675.53, 0.5, None),
    (125.538, 10.81, (1.497, 81.6)),
    (400.966, 4.02, None),
    (-1054.0, 4.6, (1.8061, 40.7)),  # 5
    (346.222, 30.71, None),
    (85.24, 3.5, (1.744, 44.9)),
    (44.107, 15.64, (1.497, 81.6)),
    (197.373, 19.79, None),
    (213.977, 4.24, (1.80518, 25.5)),  # 10
    (-213.977, 2.3, (1.883, 40.8)),
    (72.366, 36.51, None),
    (INF, 8.5, None),  # 13: stop
    (106.42, 5.1, (1.84666, 23.8)),
    (-67.38, 1.78, (1.69895, 30.1)),  # 15
    (54.5, 6.6, None),
    (-89.481, 1.8, (1.48749, 70.4)),
    (92.081, 5.0, None),
    (117.173, 7.8, (1.834, 37.3)),
    (-44.418, 1.8, (1.84666, 23.8)),  # 20
    (-233.292, 2.32, None),
    (69.994, 6.5, (1.48749, 70.4)),
    (546.748, 5.0, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 72.52, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8233223B2/table-2")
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
