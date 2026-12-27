"""US10101575B2/example-10: wide-angle lens, 6 elements, 0.44 mm, f/2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.44 / 2.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2, (1.883, 40.76)),  # 1
    (0.561, 0.37, None),
    (INF, 0.31, (1.514, 85.67)),
    (INF, 0.03, None),
    (INF, 0.72, (1.95906, 17.47)),  # 5
    (-2.598, 0.05, None),
    (INF, 0.1, None),  # 7: stop
    (INF, 0.2, (1.883, 40.76)),
    (1.02, 0.7, (1.6968, 55.53)),
    (-1.169, 0.03, None),  # 10
    (1.29, 0.9, (1.72916, 54.68)),
    (-0.949, 0.28, (1.95906, 17.47)),
    (-7.77, 0.21, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.42, (1.5051, 63.26)),  # 15
    (INF, -0.015768, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10101575B2/example-10")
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
