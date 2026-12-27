"""US9285568B2/example-2: miniature camera lens, 6 elements, 3.707 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.707 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.008, 0.382, (1.5346, 56.27)),  # 1: stop
    (-6.181, 0.1, None),
    (-4.754, 0.4, (1.5346, 56.27)),
    (-2.681, 0.1, None),
    (-4.876, 0.375, (1.6349, 23.89)),  # 5
    (4.659, 0.44, None),
    (-6.623, 0.4, (1.6349, 23.89)),
    (-8.406, 0.22, None),
    (5.792, 0.533, (1.5346, 56.27)),
    (-2.07, 0.488, None),  # 10
    (-3.589, 0.41, (1.5346, 56.27)),
    (1.997, 0.21, None),
    (INF, 0.1, (1.5168, 64.19)),
    (INF, 0.465, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (0.316839, 0.0, -5.68952e-02, 0.0, -4.0862e-02, 0.0, -4.77107e-02, 0.0, -1.14829e-02, 0.0, 9.1844e-03),
    2: (0.0, 0.0, -7.73235e-04, 0.0, 1.1245e-03, 0.0, -3.4304e-02, 0.0, 1.0424e-02, 0.0, 0.0),
    3: (0.0, 0.0, 9.26736e-02, 0.0, 9.8498e-03, 0.0, 2.3925e-02, 0.0, -3.48544e-02, 0.0, 0.0),
    4: (0.0, 0.0, 3.32155e-02, 0.0, -9.00402e-02, 0.0, 2.05203e-02, 0.0, 1.05044e-02, 0.0, -7.41817e-03),
    5: (13.014, 1.31941e-02, -3.17316e-02, -1.3799e-01, 7.14046e-01, -1.49221e+00, 1.40117e+00, -4.9649e-01, 4.43978e-02, 0.0, 0.0),
    6: (0.0, -2.29824e-02, 7.27525e-02, -5.78527e-02, -2.9114e-02, 8.23695e-02, 7.78482e-02, -1.85714e-01, 9.95682e-02, 0.0, 0.0),
    7: (23.746, 8.37982e-03, -3.94729e-02, -7.50992e-02, 9.14019e-02, 7.45154e-02, -2.76957e-01, 2.616e-01, -8.73102e-02, 0.0, 0.0),
    8: (0.0, 1.52895e-02, -1.99024e-01, 9.6592e-02, -5.15766e-02, -9.93932e-03, 3.8666e-02, 1.52792e-02, -1.38893e-02, 0.0, 0.0),
    9: (0.0, -1.71474e-02, -8.41826e-02, 4.53809e-02, -5.67982e-02, 6.35171e-03, 1.47237e-02, 1.15973e-02, -5.15436e-03, -3.70683e-03, 9.83753e-04),
    10: (0.0, -2.74177e-02, 1.44471e-01, 2.4864e-03, -3.61213e-02, -5.45491e-03, 2.21011e-03, 2.46892e-03, 9.77596e-04, -1.00595e-04, -3.18249e-04),
    11: (-0.689277, -1.2731e-01, 9.79963e-02, -3.96502e-03, -3.01084e-03, -2.85269e-03, -5.89552e-04, 1.36747e-04, 1.67369e-04, 0.0, 0.0),
    12: (-72.6036, 2.85756e-01, -4.38892e-01, 2.77541e-01, -8.17585e-02, 4.62904e-03, 2.45047e-03, -2.31056e-04, -6.88041e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285568B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
