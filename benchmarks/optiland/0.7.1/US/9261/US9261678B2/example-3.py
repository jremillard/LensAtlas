"""US9261678B2/example-3: camera lens, 16 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.138694, 0.4391, (1.7725, 49.6)),  # 1
    (10.378872, 0.0167, None),
    (2.370282, 0.0834, (1.618, 63.33)),
    (1.195041, 0.5558, None),
    (3.779666, 0.0834, (1.80809, 22.76)),  # 5
    (1.056083, 0.4675, None),
    (9.8319, 0.0945, (1.497, 81.54)),
    (2.093741, 0.6148, None),
    (27.791658, 0.5558, (1.8061, 40.92)),
    (-0.995985, 0.2112, (1.71736, 29.52)),  # 10
    (-11.978471, 0.0167, None),
    (9.186432, 0.2446, (1.84661, 23.78)),
    (-4.986438, 0.061, None),
    (-2.779166, 0.0834, (1.83481, 42.73)),
    (2.064869, 0.3668, (1.84139, 24.56)),  # 15
    (-3.277541, 0.3474, None),
    (INF, 0.2373, None),  # 17: stop
    (1.348934, 0.1723, (1.51633, 64.14)),
    (1.667469, 0.3263, None),
    (4.166249, 0.0834, (1.80518, 25.42)),  # 20
    (1.308194, 0.3391, (1.497, 81.54)),
    (-4.948323, 0.0167, None),
    (2.586251, 0.0834, (1.80518, 25.42)),
    (1.772978, 0.0667, None),
    (2.783511, 0.5169, (1.497, 81.54)),  # 25
    (-1.199272, 0.0834, (1.80518, 25.42)),
    (-2.830583, 0.0395, None),
    (12.978024, 0.3613, (1.72342, 37.95)),
    (-3.472502, 1.3896, None),
    (INF, 0.1278, (1.5168, 64.2)),  # 30
    (INF, 0.3756, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261678B2/example-3")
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
