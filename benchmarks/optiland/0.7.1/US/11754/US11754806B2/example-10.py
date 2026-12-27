"""US11754806B2/example-10: miniature camera lens, 8 elements, 7.81 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.81 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.234, 0.3, (1.6707, 19.2)),  # 1
    (2.616, 0.321, None),
    (INF, -0.267, None),  # 3: stop
    (2.147, 0.802, (1.5445, 56.4)),
    (1.578, 0.066, None),  # 5
    (1.584, 1.232, (1.5445, 56.4)),
    (-10.21, 0.114, None),
    (4.114, 0.25, (1.6707, 19.2)),
    (2.017, 0.432, None),
    (19.624, 0.615, (1.6503, 21.5)),  # 10
    (27.845, 0.114, None),
    (-22.152, 0.358, (1.5348, 55.7)),
    (-37.854, 0.362, None),
    (-3.771, 0.286, (1.6707, 19.2)),
    (-3.674, 0.071, None),  # 15
    (5.528, 0.296, (1.5348, 55.7)),
    (3.195, 0.749, None),
    (INF, 0.133, (1.5168, 64.2)),
    (INF, 1.743, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.471e-02, -3.386e-02, 2.283e-02, -1.492e-02, 7.242e-03, -1.932e-03, 2.51e-04, -4.405e-05, 2.339e-05),
    2: (0.0, -3.842e-02, -2.324e-02, 1.539e-02, -1.375e-02, 1.06e-02, -5.397e-03, 1.809e-03, -1.234e-04, -6.427e-05),
    4: (-4.252, 7.223e-03, -4.168e-03, 4.977e-02, -8.733e-02, 7.357e-02, -3.578e-02, 1.046e-02, -1.612e-03, 2.969e-05),
    5: (-1.134, -1.828e-01, 1.221e-01, -6.554e-02, 1.844e-02, 7.248e-03, -1.306e-02, 3.772e-03, -1.877e-03, 7.283e-04),
    6: (-3.465, -4.581e-02, 1.602e-02, 3.826e-02, -6.378e-02, 5.711e-02, -3.178e-02, 9.029e-03, -2.713e-03, -2.17e-05),
    7: (-15.9, 2.32e-02, -9.852e-02, 1.386e-01, -1.221e-01, 9.819e-02, -5.046e-02, 7.602e-03, -5.317e-03, 1.627e-03),
    8: (-7.794, -7.077e-02, -5.377e-02, 7.084e-02, -6.359e-02, 5.115e-02, -2.75e-02, 6.188e-03, -1.593e-02, 7.453e-03),
    9: (-10.04, 2.897e-02, 6.692e-03, -5.321e-02, 1.162e-01, -1.306e-01, 7.72e-02, -2.687e-02, -6.913e-03, 9.157e-03),
    10: (179.1, -1.986e-01, 5.211e-01, -9.617e-01, 1.201e+00, -9.763e-01, 5.104e-01, -1.733e-01, 3.282e-02, -2.899e-03),
    11: (250.5, -7.288e-01, 1.632e+00, -2.342e+00, 2.151e+00, -1.341e+00, 5.647e-01, -1.534e-01, 2.374e-02, -1.648e-03),
    12: (0.0, -8.849e-01, 1.939e+00, -2.526e+00, 2.055e+00, -1.134e+00, 4.34e-01, -1.088e-01, 1.661e-02, -1.309e-03),
    13: (0.0, -1.402e-03, -1.839e-01, 3.532e-01, -3.943e-01, 2.865e-01, -1.346e-01, 3.921e-02, -6.313e-03, 4.145e-04),
    14: (0.0, 3.826e-01, -7.13e-01, 6.694e-01, -4.295e-01, 1.928e-01, -5.836e-02, 1.102e-02, -1.211e-03, 7.183e-05),
    15: (0.0, 3.236e-01, -4.741e-01, 3.625e-01, -1.825e-01, 6.297e-02, -1.462e-02, 2.189e-03, -1.909e-04, 6.47e-06),
    16: (4.44, -1.477e-01, 6.131e-03, 1.256e-02, -1.786e-03, -4.967e-04, 2.174e-04, -2.987e-05, 9.196e-07, -2.305e-07),
    17: (-35.86, -1.002e-01, 1.222e-02, 7.383e-03, -3.669e-03, 7.99e-04, -1.125e-04, 1.114e-05, -4.75e-07, 4.654e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11754806B2/example-10")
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
