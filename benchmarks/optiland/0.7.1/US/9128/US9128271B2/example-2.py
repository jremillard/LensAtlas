"""US9128271B2/example-2: wide-angle lens, 16 elements, 1 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 1 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.6181, 0.47, (1.83481, 42.73)),  # 1
    (6.2625, 0.01, None),
    (2.2509, 0.17, (1.834, 37.16)),
    (1.1452, 0.4, None),
    (1.9944, 0.06, (1.834, 37.16)),  # 5
    (1.0119, 0.47, None),
    (38.8464, 0.06, (1.834, 37.16)),
    (1.5289, 0.23, None),
    (3964.3568, 0.54, (1.8, 29.84)),
    (-3.1807, 0.01, None),  # 10
    (7.1864, 0.85, (1.48749, 70.23)),
    (-0.9088, 0.06, (1.85026, 32.27)),
    (-1.1993, 0.07, None),
    (-2.0523, 0.9, (1.48749, 70.23)),
    (-1.3262, 0.09, None),  # 15
    (INF, 0.19, None),  # 16: stop
    (-1.1482, 0.06, (1.54072, 47.23)),
    (2.0648, 0.23, (1.84661, 23.78)),
    (-3.8228, 0.48, None),
    (-10.1207, 0.25, (1.497, 81.54)),  # 20
    (-1.8924, 0.01, None),
    (3.9976, 0.34, (1.497, 81.54)),
    (-1.335, 0.07, (1.84661, 23.78)),
    (-4.8819, 0.07, None),
    (3.1036, 0.11, (1.84661, 23.78)),  # 25
    (1.625, 0.1, None),
    (3.0287, 0.63, (1.62041, 60.29)),
    (-1.2664, 0.23, (1.90366, 31.32)),
    (-2.5836, 0.3, None),
    (INF, 0.14, (1.51632, 64)),  # 30
    (INF, 1.14, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9128271B2/example-2")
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
