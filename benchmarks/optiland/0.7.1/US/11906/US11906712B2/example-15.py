"""US11906712B2/example-15: wide-angle lens, 8 elements, 0.323 mm, f/3.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 12
EPD = 0.323 / 3.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.071, 0.45, (1.883, 40.7)),  # 1
    (1.313, 1.363, None),
    (-48.229, 0.3, (1.883, 40.7)),
    (1.823, 0.399, None),
    (INF, 2.06, (1.883, 40.7)),  # 5
    (INF, 3.24, (1.883, 40.7)),
    (INF, 2.63, (1.883, 40.7)),
    (INF, 0.05, None),
    (2.385, 0.4, (1.883, 40.7)),
    (0.995, 0.6, (1.6477, 33.8)),  # 10
    (-3.569, 0.05, None),
    (INF, 0.05, None),  # 12: stop
    (1.254, 0.47, (1.9229, 18.9)),
    (0.71, 0.647, (1.4387, 94.9)),
    (-1.313, 0.147, None),  # 15
    (-2.568, 0.4, (2.0033, 28.3)),
    (0.837, 1.188, (1.883, 40.7)),
    (-1.606, 0.4, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.03, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906712B2/example-15")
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
