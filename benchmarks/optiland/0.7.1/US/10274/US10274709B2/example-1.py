"""US10274709B2/example-1: camera lens, 14 elements, 116.362 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 116.362 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (92.1548, 4.75, (1.48749, 70.24)),  # 1
    (-227.30838, 0.15, None),
    (45.46342, 6.55, (1.497, 81.54)),
    (-145.56, 1.3, (1.7495, 35.28)),
    (39.0618, 0.6, None),  # 5
    (47.51551, 3.87, (1.8515, 40.78)),
    (429.85501, 3.231, None),
    (-204.55655, 1.3, (1.83481, 42.72)),
    (34.01646, 4.0, None),
    (-67.3306, 1.31, (1.51742, 52.43)),  # 10
    (33.76, 5.39, (1.8, 29.84)),
    (-133.90218, 20.862, None),
    (INF, 2.0, None),  # 13: stop
    (99.97122, 6.45, (1.497, 81.54)),
    (-35.465, 1.3, (1.72, 43.69)),  # 15
    (-70.4954, 24.855, None),
    (-120.66013, 2.74, (1.70154, 41.24)),
    (-50.75168, 1.5, None),
    (154.14868, 4.98, (1.497, 81.54)),
    (-37.888, 1.3, (1.62588, 35.7)),  # 20
    (-202.26127, 26.884, None),
    (-51.37287, 1.31, (1.804, 46.58)),
    (39.448, 5.38, (1.834, 37.16)),
    (INF, 36.746, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.022, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274709B2/example-1")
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
