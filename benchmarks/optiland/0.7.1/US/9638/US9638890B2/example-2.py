"""US9638890B2/example-2: wide-angle lens, 11 elements, 4.098 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 4.098 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.95221, 3.26, (1.51633, 64.14)),  # 1
    (48.44357, 0.1, None),
    (14.66909, 1.0, (1.71299, 53.87)),
    (6.31383, 3.005, None),
    (32.14966, 0.8, (1.71299, 53.87)),  # 5
    (5.98668, 2.559, None),
    (-17.64405, 5.0, (1.8, 25)),
    (-20.49538, 0.1, None),
    (18.73879, 1.387, (1.8, 26.36)),
    (8.85934, 0.449, None),  # 10
    (11.36478, 4.5, (1.79999, 29.9)),
    (-56.36876, 3.324, None),
    (INF, 2.08, None),  # 13: stop
    (-42.91383, 4.204, (1.74734, 53.27)),
    (-12.08141, 0.1, None),  # 15
    (29.86304, 2.702, (1.618, 63.33)),
    (-8.45189, 0.837, (1.9, 25.62)),
    (-29.05389, 0.1, None),
    (13.25979, 0.81, (1.50736, 53.64)),
    (6.37036, 3.036, (1.497, 81.54)),  # 20
    (-64.28962, 5.0, None),
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 2.694, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638890B2/example-2")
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
