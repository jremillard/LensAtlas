"""US7643228B2/embodiment-10: telephoto lens, 16 elements, 294 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 294 / 4.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (117.454, 9.46, (1.7576, 51)),  # 1
    (-286.088, 0.39, (1.7088, 21.6)),
    (-247.645, 0.05, (1.5963, 13.9)),
    (-308.068, 0.15, None),
    (112.842, 6.22, (1.487, 70.4)),  # 5
    (834.964, 5.13, None),
    (-256.907, 3.4, (1.8564, 25.1)),
    (203.308, 0.15, None),
    (50.401, 7.14, (1.487, 70.4)),
    (114.624, 8.24, None),  # 10
    (48.365, 3.0, (1.6192, 60.3)),
    (33.797, 11.11, None),
    (INF, 0.0, None),  # 13: stop
    (INF, 4.0, None),
    (165.324, 3.2, (1.7329, 26.9)),  # 15
    (-177.058, 2.0, (1.885, 41)),
    (81.708, 33.37, None),
    (101.698, 1.6, (1.85, 23)),
    (27.778, 6.64, (1.6195, 36.2)),
    (-55.388, 0.4, None),  # 20
    (74.332, 4.06, (1.8615, 27)),
    (-51.973, 1.5, (1.78, 50)),
    (25.549, 5.92, None),
    (-27.265, 1.5, (1.78, 50)),
    (-57.332, 2.68, None),  # 25
    (46.891, 7.0, (1.5388, 48.1)),
    (-30.034, 2.73, (1.885, 41)),
    (-70.163, 65.50864, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643228B2/embodiment-10")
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
