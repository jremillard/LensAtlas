"""US11042013B2/example-4: telephoto lens, 8 elements, 31 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 303.0
STOP = 7
EPD = 31 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-340.0, 6.0, (1.804, 46.58)),  # 1
    (-62.37, 0.7, None),
    (20.82, 4.66, (1.804, 46.58)),
    (75.99, 3.54, None),
    (-77.02, 1.2, (1.59551, 39.24)),  # 5
    (10.8, 4.39, None),
    (INF, 2.92, None),  # 7: stop
    (-29.88, 4.5, (1.56732, 42.82)),
    (83.42, 1.21, None),
    (1541.69, 8.0, (1.691, 54.82)),  # 10
    (-21.44, 2.2, None),
    (29.66, 5.25, (1.603, 65.44)),
    (-22.26, 0.92, None),
    (-21.38, 1.5, (1.62004, 36.26)),
    (21.05, 4.31, None),  # 15
    (35.82, 5.81, (1.713, 53.87)),
    (-33.32, 1.37, None),
    (INF, 20.0, (1.58913, 61.14)),
    (INF, 6.0, None),
    (INF, 1.1, (1.51823, 58.9)),  # 20
    (INF, 3.95, None),
    (INF, 0.049034, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11042013B2/example-4")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
