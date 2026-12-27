"""US9612424B2/example-3: camera lens, 15 elements, 1 mm, f/1.9. Optiland 0.7.1.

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
    (2.85584, 0.3174, (1.6968, 55.53)),  # 1
    (57.348013, 0.008, None),
    (3.670022, 0.088, (1.618, 63.33)),
    (0.933027, 0.3779, None),
    (1.629257, 0.064, (1.618, 63.33)),  # 5
    (0.960176, 0.2858, None),
    (-1.223011, 0.068, (1.72047, 34.71)),
    (1.887217, 0.1658, None),
    (14.813114, 0.2105, (1.883, 40.76)),
    (-1.704882, 0.0078, None),  # 10
    (3.755185, 0.3398, (1.84661, 23.78)),
    (38.186375, 0.5177, None),
    (4.194478, 0.206, (1.497, 81.54)),
    (-2.014008, 0.011, None),
    (17.196508, 0.06, (1.51823, 58.9)),  # 15
    (2.203429, 0.1079, None),
    (INF, 0.2608, None),  # 17: stop
    (3.488653, 0.1253, (1.84661, 23.78)),
    (17.896435, 0.1443, None),
    (1.152695, 0.056, (1.84661, 23.78)),  # 20
    (0.730268, 0.3205, (1.603, 65.44)),
    (-2.260322, 0.0139, None),
    (-5.05084, 0.048, (1.59551, 39.24)),
    (0.91088, 0.1459, None),
    (-8.364598, 0.3002, (1.497, 81.54)),  # 25
    (-0.654389, 0.0719, (1.883, 40.76)),
    (-2.041989, 0.008, None),
    (4.232574, 0.2617, (1.883, 40.76)),
    (-1.809584, 0.1999, None),
    (INF, 0.0919, (1.51633, 64.14)),  # 30
    (INF, 1.1196, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612424B2/example-3")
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
