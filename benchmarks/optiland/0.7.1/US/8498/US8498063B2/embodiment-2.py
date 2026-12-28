"""US8498063B2/embodiment-2: camera lens, 11 elements, 84.91 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 84.91 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.047, 11.039, (1.618, 63.4)),  # 1
    (-1761.28, 0.1, None),
    (46.636, 7.127, (1.8042, 46.5)),
    (104.034, 3.042, None),
    (525.858, 4.21, (1.69895, 30.1)),  # 5
    (28.829, 1.296, None),
    (32.277, 8.907, (1.497, 81.6)),
    (332.868, 3.435, None),
    (-1251.008, 3.978, (1.84666, 23.8)),
    (-65.462, 1.5, (1.744, 44.9)),  # 10
    (32.268, 14.584, None),
    (INF, 6.913, None),  # 12: stop
    (78.628, 1.5, (1.62004, 36.3)),
    (28.442, 7.177, (1.83481, 42.7)),
    (-56.304, 0.457, None),  # 15
    (-45.501, 1.0, (1.62588, 35.7)),
    (197.169, 4.322, None),
    (182.553, 4.5, (1.834, 37.3)),
    (-48.829, 4.17, None),
    (-39.125, 1.3, (1.84666, 23.8)),  # 20
    (-233.572, 17.656, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 0.521, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498063B2/embodiment-2")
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
