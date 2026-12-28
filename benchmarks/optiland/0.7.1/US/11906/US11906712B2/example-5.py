"""US11906712B2/example-5: wide-angle lens, 8 elements, 0.349 mm, f/5. Optiland 0.7.1.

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
EPD = 0.349 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.741, 0.45, (1.883, 40.7)),  # 1
    (0.893, 0.977, None),
    (-3.526, 0.3, (1.883, 40.7)),
    (3.26, 0.187, None),
    (INF, 5.485, (1.5163, 64.1)),  # 5
    (INF, 0.1, None),
    (2.243, 0.3, (1.883, 40.7)),
    (0.907, 0.617, (1.6989, 30.1)),
    (-3.122, 0.05, None),
    (INF, 0.05, None),  # 10: stop
    (1.356, 0.4, (1.9229, 18.9)),
    (0.614, 1.2, (1.4387, 94.9)),
    (-0.887, 0.1, None),
    (76.731, 0.4, (1.883, 40.7)),
    (0.685, 1.322, (1.4875, 70.2)),  # 15
    (-1.19, 0.1, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.03, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906712B2/example-5")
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
