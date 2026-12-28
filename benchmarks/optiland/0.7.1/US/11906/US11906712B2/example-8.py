"""US11906712B2/example-8: wide-angle lens, 8 elements, 0.341 mm, f/5. Optiland 0.7.1.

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
EPD = 0.341 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.109, 0.45, (1.883, 40.7)),  # 1
    (1.153, 0.697, None),
    (3.094, 0.3, (1.883, 40.7)),
    (0.83, 0.439, None),
    (INF, 2.299, (1.883, 40.7)),  # 5
    (INF, 0.092, None),
    (2.778, 0.3, (1.883, 40.7)),
    (1.087, 0.569, (1.7552, 27.5)),
    (-2.058, 0.233, None),
    (INF, 0.05, None),  # 10: stop
    (1.451, 0.4, (1.9229, 18.9)),
    (0.555, 0.621, (1.4387, 94.9)),
    (-1.0, 0.1, None),
    (-6.761, 0.4, (1.9229, 18.9)),
    (2.698, 0.71, (1.883, 40.7)),  # 15
    (-1.255, 0.5, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.03, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906712B2/example-8")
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
