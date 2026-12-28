"""US11906712B2/example-3: wide-angle lens, 9 elements, 0.363 mm, f/5. Optiland 0.7.1.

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
EPD = 0.363 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.106, 0.45, (1.883, 40.7)),  # 1
    (0.816, 0.822, None),
    (-3.319, 0.3, (1.883, 40.7)),
    (8.49, 0.128, None),
    (INF, 2.9, (1.883, 40.7)),  # 5
    (INF, 0.1, None),
    (3.264, 0.3, (1.883, 40.7)),
    (1.01, 0.565, (1.7847, 25.7)),
    (-3.855, 0.05, None),
    (INF, 0.05, None),  # 10: stop
    (1.641, 0.4, (1.9229, 18.9)),
    (0.783, 0.605, (1.4387, 94.9)),
    (-1.767, 0.1, None),
    (3.566, 0.672, (1.883, 40.7)),
    (-0.887, 0.4, (1.7618, 26.5)),  # 15
    (1.175, 0.138, None),
    (2.116, 0.677, (1.883, 40.7)),
    (-1.728, 0.3, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.03, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906712B2/example-3")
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
