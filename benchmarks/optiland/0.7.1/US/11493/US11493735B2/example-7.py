"""US11493735B2/example-7: miniature camera lens, 9 elements, 5.66 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.66 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.518, 0.736, (1.5443, 55.9)),  # 1: stop
    (31.009, 0.054, None),
    (3.925, 0.229, (1.6707, 19.2)),
    (2.57, 0.457, None),
    (29.71, 0.346, (1.5443, 55.9)),  # 5
    (-104.761, 0.162, None),
    (-13.488, 0.371, (1.5443, 55.9)),
    (-14.904, 0.023, None),
    (-49.11, 0.296, (1.5443, 55.9)),
    (-16.373, 0.091, None),  # 10
    (5.355, 0.341, (1.5443, 55.9)),
    (7.468, 0.431, None),
    (-3.732, 0.307, (1.6707, 19.2)),
    (-3.987, 0.099, None),
    (6.046, 0.558, (1.5443, 55.9)),  # 15
    (27.284, 0.538, None),
    (11.944, 0.667, (1.5443, 55.9)),
    (2.237, 0.28, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.674, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.167, -1.252e-04, -1.68e-03, 1.484e-03, -1.216e-03, 3.543e-04, 2.936e-05, -2.223e-05),
    2: (0.0, -2.111e-02, 2.828e-02, -1.893e-02, 7.11e-03, -1.096e-03, -5.406e-05, 1.615e-05),
    3: (-14.29, -3.713e-02, 3.368e-02, -1.531e-02, 4.589e-03, -1.151e-03, 5.054e-04, -1.429e-04),
    4: (-10.14, 2.14e-02, -1.763e-02, 1.865e-02, -8.938e-03, 2.384e-03, -3.275e-04, 1.327e-04),
    5: (-1122.0, -1.142e-02, -7.03e-03, 3.938e-04, -9.369e-04, 7.493e-04, 8.196e-05, 5.612e-05),
    6: (0.0, -3.084e-02, -1.095e-02, -1.957e-03, 1.59e-03, 6.156e-04, 3.134e-05, -5.512e-05),
    7: (0.0, -1.961e-02, -1.887e-02, 4.343e-03, 9.51e-04, 1.857e-04, -1.885e-05, -5.994e-05),
    8: (0.0, -3.074e-02, -1.489e-02, 1.204e-03, 1.367e-03, 1.339e-04, -1.718e-04, -2.919e-05),
    9: (0.0, -3.488e-02, -1.442e-02, -9.967e-04, 1.221e-04, 5.809e-04, 2.329e-04, -9.013e-05),
    10: (0.0, -2.174e-02, -1.753e-02, 2.224e-04, 1.377e-03, 1.018e-04, -1.744e-04, 5.995e-05),
    11: (0.0, -2.089e-02, -8.684e-03, -6.897e-04, -1.15e-03, 1.452e-04, 1.984e-04, -6.437e-05),
    12: (0.0, -1.936e-02, 9.337e-03, -5.28e-03, -1.809e-03, 1.857e-03, -4.946e-04, 4.405e-05),
    13: (0.7111, 5.083e-03, 1.989e-02, -1.52e-02, 5.753e-03, -1.063e-03, 6.943e-05, 8.464e-07),
    14: (-9.805, -1.636e-02, 2.116e-02, -1.178e-02, 3.44e-03, -5.057e-04, 3.082e-05, -3.357e-07),
    15: (0.3723, -8.396e-03, 9.039e-04, -2.582e-03, 6.439e-04, -9.986e-05, 9.79e-06, -4.408e-07),
    16: (0.0, 1.357e-02, -3.519e-03, -6.434e-04, 1.743e-04, -1.124e-05, 1.673e-07, 1.257e-09),
    17: (5.022, -8.303e-02, 1.865e-02, -2.35e-03, 2.139e-04, -1.422e-05, 5.836e-07, -1.049e-08),
    18: (-4.796, -5.18e-02, 1.41e-02, -2.838e-03, 3.581e-04, -2.648e-05, 1.029e-06, -1.59e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493735B2/example-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
