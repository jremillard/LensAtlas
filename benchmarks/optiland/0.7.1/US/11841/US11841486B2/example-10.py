"""US11841486B2/example-10: telephoto lens, 16 elements, 87.302 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 87.302 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (272.44778, 3.3, (2.0509, 26.94)),  # 1
    (1081.40696, 0.1, None),
    (89.65014, 3.0, (1.59282, 68.62)),
    (152.15669, 0.1, None),
    (74.09242, 6.0, (1.59282, 68.62)),  # 5
    (263.34977, 0.1, None),
    (107.02621, 1.5, (1.85896, 22.73)),
    (78.42749, 10.01, (1.76212, 31.6)),
    (-175.82899, 1.0, None),
    (-144.21433, 1.5, (1.85896, 22.73)),  # 10
    (80.87758, 4.51, (1.56883, 56.36)),
    (716.45491, 5.217, None),
    (INF, 5.0, None),  # 13: stop
    (-38.44224, 1.0, (1.87904, 40.1)),
    (130.29249, 6.01, (1.5941, 60.47)),  # 15
    (-33.25476, 0.6, None),
    (-351.00941, 4.0, (2.00272, 19.32)),
    (-45.80501, 1.5, (1.64173, 39.35)),
    (36.04598, 15.702, None),
    (43.30755, 7.389, (1.59522, 67.73)),  # 20
    (-236.34955, 0.1, None),
    (90.49741, 7.652, (1.83481, 42.72)),
    (-46.09199, 1.36, (1.6727, 32.1)),
    (27.92315, 4.075, None),
    (30.7485, 9.035, (1.65463, 48.36)),  # 25
    (-201.70415, 2.1, None),
    (-51.13607, 1.35, (1.48749, 70.44)),
    (76.1289, 21.401, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-10")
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
