"""US8873159B2/embodiment-1: camera lens, 10 elements, 51.89 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.89 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (209.731, 5.49, (1.7725, 49.6)),  # 1
    (-116.465, 0.33, None),
    (43.335, 4.34, (1.7725, 49.6)),
    (96.839, 3.82, None),
    (-88.655, 1.7, (1.74077, 27.8)),  # 5
    (24.344, 0.14, None),
    (24.771, 7.88, (1.883, 40.8)),
    (-153.225, 2.0, None),
    (301.299, 4.42, (1.84666, 23.8)),
    (-31.575, 1.2, (1.83481, 42.7)),  # 10
    (31.575, 11.309, None),
    (INF, 3.42, None),  # 12: stop
    (-26.829, 4.0, (1.76182, 26.6)),
    (24.609, 5.9, (1.883, 40.8)),
    (-33.219, 2.98, None),  # 15
    (43.349, 4.72, (1.883, 40.8)),
    (-76.762, 1.45, None),
    (-34.953, 1.4, (1.56732, 42.8)),
    (-2722.121, 19.18, None),
    (INF, 2.8, (1.5168, 64.2)),  # 20
    (INF, 0.5, None),
    (INF, 0.004792, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873159B2/embodiment-1")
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
