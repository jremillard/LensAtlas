"""US12596240B2/embodiment-1: camera lens, 8 elements, 21.999 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 21.999 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.837, 0.889, (1.5731, 37.65)),  # 1
    (-20.302, 1.869, None),
    (-11.842, 0.4, (1.6422, 22.4)),
    (8.631, 0.4, None),
    (7.439, 0.701, (1.5445, 55.96)),  # 5
    (-1016.183, 0.459, None),
    (-244.855, 1.007, (1.5445, 55.96)),
    (-4.791, 1.0, None),  # 8: stop
    (-23.864, 0.4, (1.5445, 55.96)),
    (3.953, 2.049, None),  # 10
    (7.996, 0.959, (1.6714, 19.27)),
    (20.258, 6.022, None),
    (-26.885, 0.6, (1.6714, 19.27)),
    (-127.054, 1.443, None),
    (-14.148, 1.06, (1.5731, 37.65)),  # 15
    (-18.241, 1.822, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.1639e-05, 6.0054e-05, 8.6396e-06, -2.2041e-07),
    2: (0.0, 5.8633e-04, 7.3252e-05, 7.4744e-06, -5.8661e-07),
    3: (0.0, -7.0037e-04, -1.9898e-04, -1.8774e-05, 2.9685e-07),
    4: (0.0, -1.1742e-03, -1.9647e-04, -2.4243e-05, 5.3635e-06),
    5: (0.0, -1.2977e-03, -9.0202e-05, -2.2704e-06, 9.5701e-07),
    6: (0.0, 1.037e-03, 1.7134e-05, 2.3538e-06, -1.74e-06),
    7: (0.0, -5.1023e-04, -4.747e-06, -9.8158e-06, 3.7361e-07),
    8: (0.0, -2.8113e-04, -5.1933e-05, -6.3363e-06, 3.654e-07),
    9: (0.0, 8.8416e-03, -1.497e-03, 1.9667e-04, -1.3207e-05),
    10: (0.0, 7.6657e-03, -7.8779e-04, 1.242e-04, -4.5422e-06),
    11: (0.0, -6.0882e-03, 3.6197e-04, -4.1107e-05, 2.7115e-06),
    12: (0.0, -6.6253e-03, 2.4105e-04, -3.3557e-05, 1.3859e-06),
    13: (0.0, 2.0583e-04, 2.7586e-04, -2.5465e-05, -2.7532e-07),
    14: (0.0, 1.4314e-03, 3.1864e-04, -8.5224e-06, -1.12e-06),
    15: (0.0, -4.2498e-04, 1.1331e-04, 1.8972e-05, -8.916e-07),
    16: (0.0, -1.8677e-03, 9.7671e-05, -1.752e-07, 2.0773e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12596240B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
