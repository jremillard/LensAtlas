"""US11841486B2/example-11: telephoto lens, 17 elements, 79.213 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 79.213 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-386.94657, 1.8, (1.6968, 55.53)),  # 1
    (119.46581, 2.5, None),
    (207.26394, 4.0, (1.95375, 32.32)),
    (-238.96341, 0.1, None),
    (76.64894, 4.5, (1.59522, 67.73)),  # 5
    (248.42469, 0.1, None),
    (63.92071, 5.5, (1.43875, 94.66)),
    (216.59149, 0.1, None),
    (107.16236, 1.5, (1.85025, 30.05)),
    (85.24799, 7.998, (1.65412, 39.68)),  # 10
    (-205.11243, 1.0, None),
    (-197.70982, 1.5, (1.92119, 23.96)),
    (90.62875, 4.51, (1.4586, 90.19)),
    (-30275.61759, 8.13, None),
    (INF, 5.043, None),  # 15: stop
    (-43.4942, 1.0, (1.8919, 37.13)),
    (185.12129, 6.01, (1.7725, 49.6)),
    (-44.59399, 0.6, None),
    (-428.71303, 4.0, (2.1042, 17.02)),
    (-76.0592, 1.5, (1.58144, 40.75)),  # 20
    (37.0098, 14.864, None),
    (36.00466, 5.851, (1.59522, 67.73)),
    (-124.44012, 0.1, None),
    (829.97224, 5.14, (1.90043, 37.37)),
    (-51.93826, 1.36, (1.6727, 32.1)),  # 25
    (28.1082, 3.3, None),
    (34.48127, 9.174, (1.7725, 49.6)),
    (-110.39811, 2.231, None),
    (-38.11168, 1.35, (1.48749, 70.44)),
    (89.57871, 21.429, None),  # 30
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-11")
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
