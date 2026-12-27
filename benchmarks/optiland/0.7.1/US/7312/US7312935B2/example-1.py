"""US7312935B2/example-1: camera lens, 8 elements, 51.8 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.8 / 1.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.846, 4.74, (1.8388, 44.3)),  # 1
    (1059.047, 1.5, None),
    (30.372, 3.56, (1.885, 41)),
    (49.954, 1.71, None),
    (132.86, 4.99, (1.6766, 29.9)),  # 5
    (19.377, 7.49, None),
    (INF, 8.19, None),  # 7: stop
    (-17.653, 1.8, (1.8442, 23.5)),
    (-149.083, 3.91, (1.6604, 56.8)),
    (-31.705, 1.0, (1.6356, 22.7)),  # 10
    (-26.006, 0.15, None),
    (-124.728, 4.66, (1.8813, 41.2)),
    (-30.469, 0.15, None),
    (104.212, 3.29, (1.78, 50)),
    (-226.181, 37.497595, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-1")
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
