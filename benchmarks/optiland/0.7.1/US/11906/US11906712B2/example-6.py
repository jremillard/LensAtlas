"""US11906712B2/example-6: wide-angle lens, 8 elements, 0.325 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 10
EPD = 0.325 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.281, 0.45, (1.883, 40.7)),  # 1
    (0.82, 0.782, None),
    (10.015, 0.3, (1.883, 40.7)),
    (1.209, 0.247, None),
    (INF, 1.739, (1.883, 40.7)),  # 5
    (INF, 0.1, None),
    (2.762, 0.3, (1.883, 40.7)),
    (0.581, 0.564, (1.6727, 32.1)),
    (-1.2, 0.05, None),
    (INF, 0.05, None),  # 10: stop
    (-7.912, 0.4, (1.9229, 18.9)),
    (-6.491, 0.539, (1.4387, 94.9)),
    (-1.353, 0.1, None),
    (14.435, 0.4, (1.9229, 18.9)),
    (0.774, 0.667, (1.883, 40.7)),  # 15
    (-2.354, 0.05, None),
    (INF, 1.2, (1.883, 40.7)),
    (INF, 0.1, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.03, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906712B2/example-6")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
