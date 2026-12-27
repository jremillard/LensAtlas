"""US10401593B2/example-9: camera lens, 9 elements, 16.251 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.251 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.97009, 3.0, (1.85896, 22.73)),  # 1
    (12.06472, 2.7, None),
    (INF, 1.4, (1.5168, 64.2)),
    (12.44048, 5.563, None),
    (24.28282, 4.5, (1.804, 46.58)),  # 5
    (-14.45947, 1.26, (1.51742, 52.43)),
    (-308.5578, 8.331, None),
    (INF, 1.032, None),  # 8: stop
    (12.14036, 3.7, (1.95375, 32.32)),
    (40.09335, 0.9, None),  # 10
    (INF, 1.0, (1.87614, 21.19)),
    (10.15102, 1.8, None),
    (62.9512, 5.01, (1.59522, 67.73)),
    (-8.1, 1.763, (2.00069, 25.46)),
    (-15.21517, 0.1, None),  # 15
    (115.19402, 2.5, (2.001, 29.13)),
    (-38.51715, 5.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 9.04, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10401593B2/example-9")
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
