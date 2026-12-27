"""US11754806B2/example-6: miniature camera lens, 8 elements, 7.69 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.69 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.672, 0.3, (1.6707, 19.2)),  # 1
    (3.066, 0.31, None),
    (INF, -0.28, None),  # 3: stop
    (2.241, 0.682, (1.5445, 56.4)),
    (1.815, 0.042, None),  # 5
    (1.64, 0.99, (1.5445, 56.4)),
    (34.529, 0.041, None),
    (4.735, 0.585, (1.6707, 19.2)),
    (4.835, 1.064, None),
    (-3.518, 0.366, (1.6503, 21.5)),  # 10
    (-6.901, 0.065, None),
    (-4.239, 0.289, (1.5348, 55.7)),
    (-4.711, 0.247, None),
    (-2.24, 0.317, (1.6707, 19.2)),
    (-2.292, 0.03, None),  # 15
    (3.831, 0.357, (1.5348, 55.7)),
    (2.5, 0.615, None),
    (INF, 0.133, (1.5168, 64.2)),
    (INF, 1.622, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -4.799e-02, -2.302e-02, 2.211e-02, -1.516e-02, 9.17e-03, -2.526e-03, -5.051e-04, 4.61e-04, -7.573e-05),
    2: (0.0, -6.575e-02, -2.308e-02, 2.861e-02, -1.75e-02, 8.864e-03, -3.679e-03, 2.16e-03, -1.317e-03, 3.204e-04),
    4: (-4.214, 2.168e-02, -5.655e-03, 4.2e-02, -7.818e-02, 7.627e-02, -3.948e-02, 8.928e-03, -6.247e-06, -2.509e-04),
    5: (-0.765, -1.631e-01, 1.211e-01, -5.934e-02, 1.266e-02, 5.296e-03, -1.228e-02, 4.111e-03, -2.173e-03, 1.265e-03),
    6: (-3.625, -4.023e-02, 3.598e-02, 2.457e-02, -6.684e-02, 6.109e-02, -3.222e-02, 5.263e-03, -3.151e-03, 2.167e-03),
    7: (0.0, -1.228e-02, -2.825e-03, 9.033e-02, -1.187e-01, 8.978e-02, -7.32e-02, 6.468e-03, 2.048e-02, -6.734e-04),
    8: (-3.502, -5.306e-02, -2.028e-02, 1.103e-01, -1.107e-01, 3.878e-02, -3.329e-02, 1.555e-02, 6.641e-03, 1.549e-03),
    9: (-18.26, -1.334e-02, -2.633e-03, -2.806e-02, 1.129e-01, -1.581e-01, 8.063e-02, 4.892e-04, -7.188e-03, 1.731e-03),
    10: (0.0, -1.832e-01, 4.1e-01, -9.55e-01, 1.231e+00, -9.79e-01, 4.963e-01, -1.765e-01, 4.107e-02, -2.429e-03),
    11: (0.0, -6.03e-01, 1.51e+00, -2.348e+00, 2.175e+00, -1.332e+00, 5.64e-01, -1.552e-01, 2.318e-02, -1.689e-03),
    12: (0.0, -7.084e-01, 1.776e+00, -2.483e+00, 2.058e+00, -1.126e+00, 4.379e-01, -1.103e-01, 1.457e-02, -1.317e-03),
    13: (0.0, -3.133e-02, -1.567e-01, 3.416e-01, -3.951e-01, 2.863e-01, -1.345e-01, 3.955e-02, -6.113e-03, 2.762e-04),
    14: (0.0, 3.201e-01, -6.406e-01, 6.423e-01, -4.265e-01, 1.957e-01, -5.825e-02, 1.064e-02, -1.384e-03, 9.141e-05),
    15: (0.0, 3.145e-01, -4.686e-01, 3.678e-01, -1.821e-01, 6.279e-02, -1.476e-02, 2.134e-03, -1.976e-04, 1.527e-05),
    16: (2.973, -1.295e-01, -1.408e-02, 1.75e-02, -2.345e-03, -1.075e-03, 1.789e-04, -1.195e-05, 3.611e-07, 2.561e-06),
    17: (-28.86, -6.392e-02, 4.175e-03, 5.234e-03, -3.372e-03, 8.851e-04, -1.159e-04, 5.744e-06, -1.526e-06, 3.642e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11754806B2/example-6")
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
