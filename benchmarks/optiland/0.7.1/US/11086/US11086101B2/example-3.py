"""US11086101B2/example-3: wide-angle lens, 11 elements, 6.231 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 6.231 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.87585, 2.35, (1.7725, 49.6)),  # 1
    (10.26643, 3.34, None),
    (23.98787, 1.3, (1.7725, 49.6)),
    (10.6506, 3.01, None),
    (INF, 1.1, (1.7725, 49.6)),  # 5
    (17.41308, 3.97, None),
    (20.84659, 4.53, (1.734, 51.47)),
    (-20.84659, 2.05, None),
    (23.15832, 1.31, (1.70154, 41.24)),
    (7.83393, 1.31, None),  # 10
    (33.88908, 4.32, (1.84666, 23.78)),
    (INF, 5.81, None),
    (INF, 4.77, None),  # 13: stop
    (64.21094, 3.53, (1.7725, 49.6)),
    (-15.56906, 0.2, None),  # 15
    (28.2834, 0.87, (1.58144, 40.89)),
    (11.27458, 0.42, None),
    (14.91348, 5.72, (1.48749, 70.44)),
    (-9.644, 0.88, (1.84666, 23.78)),
    (-43.60529, 0.55, None),  # 20
    (90.4584, 3.1, (1.7725, 49.6)),
    (-26.98842, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.804, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11086101B2/example-3")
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
