"""US9851530B2/example-2: camera lens, 12 elements, 35.018 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 35.018 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.65122, 3.5, (1.883, 40.76)),  # 1
    (-232.07002, 0.1, None),
    (108.09062, 1.0, (1.84666, 23.78)),
    (18.69234, 1.776, None),
    (21.04681, 3.121, (1.92286, 18.9)),  # 5
    (45.25263, 6.424, None),
    (INF, 2.019, None),  # 7: stop
    (-32.83587, 0.75, (1.69895, 30.13)),
    (60.03509, 4.31, None),
    (-12.97209, 1.0, (1.92286, 20.88)),  # 10
    (-415.73288, 5.958, (1.741, 52.64)),
    (-18.37525, 0.1, None),
    (-174.08885, 4.416, (2.00272, 19.32)),
    (-29.05233, 8.339, None),
    (32.73181, 6.449, (1.497, 81.61)),  # 15
    (-44.67042, 0.75, (1.883, 40.76)),
    (-135.70383, 21.346, None),
    (34.77601, 1.14, (1.92119, 23.96)),
    (18.03657, 6.005, (1.497, 81.54)),
    (335.43687, 2.0, None),  # 20
    (71.51078, 3.0, (1.51633, 64.14)),
    (281.10027, 2.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 15.375, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9851530B2/example-2")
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
