"""US11009676B2/example-3: camera lens, 11 elements, 34.489 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 34.489 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (90.39228, 1.0, (1.6727, 32.1)),  # 1
    (27.11437, 15.722, None),
    (33.68542, 5.401, (1.8, 29.84)),
    (-232.99734, 2.194, None),
    (21.30913, 7.26, (1.618, 63.33)),  # 5
    (-34.56535, 0.8, (1.62004, 36.26)),
    (14.03959, 7.142, None),
    (INF, 7.481, None),  # 8: stop
    (-13.83387, 0.8, (1.6398, 34.47)),
    (72.48789, 7.398, (1.618, 63.33)),  # 10
    (-21.80272, 0.2, None),
    (-264.07626, 3.762, (1.6516, 58.55)),
    (-37.16619, 0.2, None),
    (76.83307, 8.552, (1.6516, 58.55)),
    (-85.69829, 1.779, None),  # 15
    (267.06657, 7.01, (1.5168, 64.2)),
    (32.6251, 7.0, (1.618, 63.33)),
    (-41.27857, 3.364, None),
    (-32.59003, 1.0, (1.91082, 35.25)),
    (-426.72108, 5.0, None),  # 20
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.295, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11009676B2/example-3")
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
