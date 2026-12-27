"""US11493735B2/example-6: miniature camera lens, 9 elements, 5.64 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.64 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.64, 0.626, (1.5443, 55.9)),  # 1
    (47.076, 0.039, None),  # 2: stop
    (4.212, 0.27, (1.6707, 19.2)),
    (2.725, 0.421, None),
    (14.525, 0.535, (1.5443, 55.9)),  # 5
    (-12.484, 0.129, None),
    (-8.497, 0.368, (1.5443, 55.9)),
    (-10.978, 0.197, None),
    (-15.452, 0.27, (1.5443, 55.9)),
    (-12.761, 0.047, None),  # 10
    (-15.675, 0.316, (1.5443, 55.9)),
    (-5.111, 0.074, None),
    (-3.937, 0.275, (1.6707, 19.2)),
    (-3.828, 0.181, None),
    (-13.14, 0.856, (1.5443, 55.9)),  # 15
    (-22.224, 0.531, None),
    (65.407, 0.751, (1.5443, 55.9)),
    (2.503, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.529, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.02946, -2.41e-03, -1.468e-03, 1.134e-03, -1.045e-03, 3.203e-04, 5.57e-05, -3.561e-05),
    2: (0.0, -2.028e-02, 2.758e-02, -1.936e-02, 6.609e-03, -6.44e-04, 3.255e-05, -7.348e-05),
    3: (-5.84, -3.587e-02, 3.15e-02, -2.255e-02, 6.9e-03, 2.717e-03, -2.12e-03, 2.621e-04),
    4: (-9.739, 2.79e-02, -2.74e-02, 1.895e-02, -8.737e-03, 2.972e-03, 8.378e-04, -4.113e-04),
    5: (0.0, -6.736e-03, -1.26e-02, 1.006e-02, -9.961e-03, 4.388e-03, 5.351e-04, -2.488e-04),
    6: (0.0, -3.241e-02, -2.264e-02, -8.969e-04, 2.503e-03, 2.956e-04, 2.801e-04, -8.304e-05),
    7: (0.0, -4.324e-02, -1.937e-02, 2.931e-03, 1.009e-03, 2.126e-03, 9.604e-04, -6.079e-04),
    8: (0.0, -2.953e-02, -1.791e-02, 2.112e-03, 4.238e-03, 5.359e-04, -5.162e-04, 3.062e-05),
    9: (0.0, 9.606e-03, -3.707e-02, 2.055e-03, -9.597e-04, 1.556e-04, 4.447e-04, -1.164e-04),
    10: (0.0, -4.588e-02, -1.436e-02, -1.003e-03, 1.766e-03, -8.685e-05, -2.003e-04, 1.125e-04),
    11: (0.0, -7.859e-02, -6.192e-03, 7.995e-03, 5.492e-04, 1.418e-05, 4.495e-05, -5.409e-05),
    12: (0.0, -1.452e-02, 2.12e-03, -1.715e-03, 5.783e-04, 1.562e-04, 5.456e-06, -1.826e-05),
    13: (1.52, -2.849e-02, 3.087e-02, -1.572e-02, 5.429e-03, -1.068e-03, 1.012e-04, -1.948e-06),
    14: (-10.06, -3.255e-02, 2.266e-02, -1.104e-02, 3.534e-03, -5.364e-04, 2.232e-05, 1.483e-06),
    15: (0.5893, 2.651e-02, -1.253e-02, -5.131e-04, 3.155e-04, -8.403e-05, 3.507e-05, -4.31e-06),
    16: (0.0, 1.452e-02, -3.403e-03, -6.78e-04, 1.978e-04, -1.327e-05, -2.625e-09, 2.034e-08),
    17: (10.35, -7.737e-02, 1.767e-02, -2.254e-03, 2.147e-04, -1.49e-05, 6.403e-07, -1.353e-08),
    18: (-4.673, -5.08e-02, 1.432e-02, -2.859e-03, 3.575e-04, -2.619e-05, 1.027e-06, -1.664e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493735B2/example-6")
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
