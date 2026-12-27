"""US9128271B2/example-4: wide-angle lens, 17 elements, 0.99 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 0.99 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.1026, 0.5, (1.83481, 42.73)),  # 1
    (5.6684, 0.01, None),
    (2.2042, 0.09, (1.834, 37.16)),
    (1.1868, 0.38, None),
    (2.0789, 0.07, (1.834, 37.16)),  # 5
    (0.9962, 0.51, None),
    (-14.9158, 0.17, (1.834, 37.16)),
    (1.2534, 0.25, None),
    (16.0813, 0.27, (1.69895, 30.13)),
    (-3.0173, 0.03, None),  # 10
    (4.6146, 0.9, (1.48749, 70.23)),
    (-0.955, 0.07, (1.85026, 32.27)),
    (-1.2115, 0.39, None),
    (-2.0124, 0.2, (1.48749, 70.23)),
    (-1.2795, 0.17, None),  # 15
    (INF, 0.18, None),  # 16: stop
    (-1.1402, 0.06, (1.54814, 45.79)),
    (2.048, 0.43, (1.84661, 23.78)),
    (-2.2137, 0.3, None),
    (-4.3271, 0.25, (1.497, 81.54)),  # 20
    (-1.0765, 0.06, (1.84661, 23.78)),
    (-1.7633, 0.03, None),
    (3.9009, 0.31, (1.497, 81.54)),
    (-1.6068, 0.06, (1.84661, 23.78)),
    (-3.9561, 0.07, None),  # 25
    (2.7328, 0.06, (1.84661, 23.78)),
    (1.532, 0.19, None),
    (3.2436, 0.56, (1.61272, 58.72)),
    (-1.231, 0.15, (1.90366, 31.32)),
    (-2.5333, 0.3, None),  # 30
    (INF, 0.14, (1.51632, 64)),
    (INF, 1.13, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9128271B2/example-4")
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
