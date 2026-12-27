"""US9128271B2/example-1: wide-angle lens, 17 elements, 1 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 1 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.4609, 0.45, (1.83481, 42.73)),  # 1
    (6.3909, 0.01, None),
    (2.1006, 0.09, (1.834, 37.16)),
    (1.1634, 0.38, None),
    (2.0842, 0.07, (1.834, 37.16)),  # 5
    (1.024, 0.47, None),
    (-19.5647, 0.06, (1.834, 37.16)),
    (1.2659, 0.26, None),
    (37.3869, 0.26, (1.69895, 30.13)),
    (-2.6868, 0.01, None),  # 10
    (4.8307, 0.78, (1.48749, 70.23)),
    (-0.9277, 0.07, (1.85026, 32.27)),
    (-1.1884, 0.06, None),
    (-2.0818, 0.97, (1.48749, 70.23)),
    (-1.3653, 0.16, None),  # 15
    (INF, 0.24, None),  # 16: stop
    (-1.1638, 0.06, (1.54814, 45.79)),
    (2.1582, 0.36, (1.84661, 23.78)),
    (-2.274, 0.29, None),
    (-4.134, 0.24, (1.497, 81.54)),  # 20
    (-1.0945, 0.08, (1.84661, 23.78)),
    (-1.6544, 0.05, None),
    (3.4492, 0.32, (1.497, 81.54)),
    (-1.5768, 0.06, (1.84661, 23.78)),
    (-5.2658, 0.15, None),  # 25
    (2.8519, 0.06, (1.84661, 23.78)),
    (1.5215, 0.17, None),
    (3.3169, 0.53, (1.61272, 58.72)),
    (-1.2464, 0.16, (1.90366, 31.32)),
    (-2.482, 0.3, None),  # 30
    (INF, 0.14, (1.51632, 64)),
    (INF, 1.13, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9128271B2/example-1")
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
