"""US11906712B2/example-2: wide-angle lens, 8 elements, 0.323 mm, f/5. Optiland 0.7.1.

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
EPD = 0.323 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.601, 0.45, (1.883, 40.7)),  # 1
    (0.918, 0.815, None),
    (5.085, 0.3, (1.883, 40.7)),
    (1.195, 0.402, None),
    (INF, 1.912, (1.883, 40.7)),  # 5
    (INF, 0.1, None),
    (6.661, 0.3, (1.883, 40.7)),
    (0.842, 0.602, (1.6477, 33.8)),
    (-1.474, 0.05, None),
    (INF, 0.05, None),  # 10: stop
    (0.995, 0.4, (1.9229, 18.9)),
    (0.597, 0.585, (1.4387, 94.9)),
    (-1.059, 0.1, None),
    (48.401, 0.4, (1.8467, 23.8)),
    (0.653, 0.657, (1.883, 40.7)),  # 15
    (-6.423, 0.274, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.03, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906712B2/example-2")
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
