"""US9128271B2/example-3: wide-angle lens, 17 elements, 1 mm, f/2.7. Optiland 0.7.1.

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
    (3.1991, 0.47, (1.83481, 42.73)),  # 1
    (5.649, 0.01, None),
    (1.9974, 0.07, (1.834, 37.16)),
    (1.106, 0.36, None),
    (1.8256, 0.06, (1.834, 37.16)),  # 5
    (0.9805, 0.49, None),
    (-18.2893, 0.06, (1.834, 37.16)),
    (1.2781, 0.24, None),
    (23.3843, 0.33, (1.69895, 30.13)),
    (-2.7244, 0.02, None),  # 10
    (6.3293, 0.84, (1.48749, 70.23)),
    (-0.9022, 0.06, (1.85026, 32.27)),
    (-1.1664, 0.12, None),
    (-1.9751, 0.68, (1.48749, 70.23)),
    (-1.3383, 0.2, None),  # 15
    (INF, 0.19, None),  # 16: stop
    (-1.1898, 0.06, (1.54814, 45.79)),
    (2.1447, 0.5, (1.84661, 23.78)),
    (-2.3957, 0.25, None),
    (-6.1556, 0.24, (1.43875, 94.93)),  # 20
    (-1.1103, 0.12, (1.80518, 25.42)),
    (-1.6359, 0.01, None),
    (3.3058, 0.29, (1.43875, 94.93)),
    (-1.7665, 0.07, (1.84661, 23.78)),
    (-5.4643, 0.16, None),  # 25
    (2.7418, 0.06, (1.84661, 23.78)),
    (1.5583, 0.12, None),
    (3.4126, 0.69, (1.618, 63.33)),
    (-1.2509, 0.13, (1.90366, 31.32)),
    (-2.5587, 0.3, None),  # 30
    (INF, 0.14, (1.51632, 64)),
    (INF, 1.16, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9128271B2/example-3")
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
