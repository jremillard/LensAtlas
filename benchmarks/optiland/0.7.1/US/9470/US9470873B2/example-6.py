"""US9470873B2/example-6: camera lens, 15 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.33808, 0.1712, (1.83481, 42.73)),  # 1
    (-54.08572, 0.0069, None),
    (1.56287, 0.0759, (1.497, 81.54)),
    (0.68363, 0.3373, None),
    (-2.11966, 0.0517, (1.84661, 23.78)),  # 5
    (1.22228, 0.3344, None),
    (-2.69911, 0.2148, (1.90366, 31.32)),
    (-1.48146, 0.1333, None),
    (1.40156, 0.1655, (1.90366, 31.32)),
    (105.03735, 0.2054, None),  # 10
    (-10.87599, 0.0517, (1.57501, 41.5)),
    (1.82025, 0.1402, None),
    (-1.30347, 0.0523, (1.84661, 23.78)),
    (-3.5905, 0.1042, (1.497, 81.54)),
    (-1.71013, 0.0069, None),  # 15
    (-9.91618, 0.1245, (1.84661, 23.78)),
    (-1.6593, 0.0793, None),
    (INF, 0.2299, None),  # 18: stop
    (3.22931, 0.085, (1.804, 46.57)),
    (-14.73196, 0.2424, None),  # 20
    (10.86565, 0.0414, (1.62588, 35.7)),
    (1.15233, 0.0517, None),
    (2.80882, 0.3173, (1.497, 81.54)),
    (-0.64662, 0.092, (1.84661, 23.78)),
    (-1.40016, 0.0069, None),  # 25
    (-12.94907, 0.0819, (1.57099, 50.8)),
    (-3.32031, 0.383, None),
    (-220.07327, 0.1672, (1.58913, 61.14)),
    (-1.455, 0.8768, None),
    (INF, 0.0793, (1.51633, 64.14)),  # 30
    (INF, 0.276, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9470873B2/example-6")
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
