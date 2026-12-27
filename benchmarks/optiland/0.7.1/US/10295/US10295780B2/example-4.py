"""US10295780B2/example-4: telephoto lens, 15 elements, 78.36 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 78.36 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (122.939, 4.44, (1.804, 46.58)),  # 1
    (-122.939, 0.1, None),
    (39.2345, 4.16, (1.53775, 74.7)),
    (221.7874, 1.26, None),
    (-159.9964, 1.1, (1.6727, 32.1)),  # 5
    (25.7668, 3.5, None),
    (28.554, 5.51, (1.618, 63.33)),
    (-118.3632, 2.18, None),
    (-102.3171, 0.92, (1.51742, 52.43)),
    (25.7862, 2.72, None),  # 10
    (-474.6884, 0.89, (1.83481, 42.72)),
    (22.3038, 3.75, (2.00069, 25.46)),
    (99.0563, 19.62, None),
    (INF, 20.53, None),  # 14: stop
    (317.6974, 4.2, (1.43875, 94.94)),  # 15
    (-41.048, 0.1, None),
    (40.3575, 6.0, (1.497, 81.54)),
    (-28.4002, 1.5, (1.74077, 27.79)),
    (-54.7673, 6.56, None),
    (-52.619, 3.65, (1.92119, 23.96)),  # 20
    (-22.8922, 0.96, (1.6935, 53.2)),
    (29.6381, 4.49, None),
    (40.5146, 5.6, (1.72, 41.98)),
    (-48.2907, 2.5, None),
    (-38.3276, 3.98, (1.883, 40.76)),  # 25
    (-25.7514, 1.57, (1.80809, 22.76)),
    (-483.2442, 27.72, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295780B2/example-4")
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
