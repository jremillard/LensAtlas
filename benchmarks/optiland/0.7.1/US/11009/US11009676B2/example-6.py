"""US11009676B2/example-6: telephoto lens, 11 elements, 73.508 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 73.508 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (81.13544, 2.16, (1.5168, 64.2)),  # 1
    (179.04208, 0.2, None),
    (46.96191, 3.104, (1.48749, 70.24)),
    (150.89626, 8.667, None),
    (23.89978, 5.74, (1.59522, 67.73)),  # 5
    (-63.16465, 0.8, (1.5168, 64.2)),
    (16.22957, 4.21, None),
    (INF, 10.457, None),  # 8: stop
    (-18.84784, 0.81, (1.54814, 45.78)),
    (27.45218, 6.814, (1.59522, 67.73)),  # 10
    (-28.03959, 0.2, None),
    (-500.88226, 3.064, (1.48749, 70.24)),
    (-53.29564, 6.011, None),
    (-606.8346, 3.069, (1.48749, 70.24)),
    (-54.36419, 1.806, None),  # 15
    (-274.92257, 5.047, (1.84666, 23.78)),
    (36.72507, 7.24, None),
    (39.45725, 5.512, (1.76182, 26.52)),
    (-64.14717, 12.15, None),
    (-33.51306, 1.0, (1.60342, 38.03)),  # 20
    (2655633.20542, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.338, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11009676B2/example-6")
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
