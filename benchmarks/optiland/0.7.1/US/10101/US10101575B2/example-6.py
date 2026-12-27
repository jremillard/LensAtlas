"""US10101575B2/example-6: wide-angle lens, 6 elements, 0.44 mm, f/2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.44 / 2.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.25, (1.883, 40.76)),  # 1
    (0.442, 0.42, None),
    (-5.14, 0.7, (1.69895, 30.13)),
    (-0.9, 0.05, None),
    (INF, 0.31, (1.514, 85.67)),  # 5
    (INF, 0.05, None),
    (INF, 0.05, None),  # 7: stop
    (INF, 0.25, (1.883, 40.76)),
    (1.578, 0.67, (1.51633, 64.14)),
    (-1.264, 0.03, None),  # 10
    (INF, 0.03, None),
    (INF, 0.03, None),
    (1.572, 0.78, (1.72916, 54.68)),
    (-0.925, 0.25, (1.95906, 17.47)),
    (-2.261, 0.36, None),  # 15
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.52, (1.5051, 63.26)),
    (INF, -0.013186, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10101575B2/example-6")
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
