"""US9523841B1/embodiment-10: miniature camera lens, 8 elements, 5.14 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.14 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.511, None),  # 1: stop
    (2.378, 0.486, (1.53, 55.8)),
    (2.23, 0.091, None),
    (2.186, 0.657, (1.544, 56)),
    (54.015, 0.05, None),  # 5
    (7.787, 0.35, (1.66, 20.4)),
    (3.147, 0.492, None),
    (9.802, 0.501, (1.544, 56)),
    (15.324, 0.076, None),
    (101.913, 0.505, (1.544, 56)),  # 10
    (11.717, 0.14, None),
    (4.554, 0.5, (1.544, 56)),
    (98.696, 0.409, None),
    (2.925, 0.459, (1.639, 23.5)),
    (1.879, 0.232, None),  # 15
    (1.459, 0.518, (1.544, 56)),
    (1.311, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.98108, -6.0307e-04, 1.8274e-03, 3.7792e-03, -4.6591e-03, 2.7599e-03, -8.9818e-04, 1.2767e-04),
    3: (-3.6952, -4.4573e-02, 2.6111e-03, 8.0974e-03, -1.0522e-02, 7.0875e-03, -2.432e-03, 3.7942e-04),
    4: (-0.093134, -7.8639e-02, 2.0735e-03, -8.3987e-03, 8.0907e-03, -3.1393e-03, 7.3571e-04, -6.1766e-05),
    5: (-1.0, -3.2314e-02, 2.3386e-02, -1.9581e-02, 8.4297e-03, -1.8996e-03, 2.6301e-04, -3.4897e-05),
    6: (-11.519, -3.6378e-02, 4.372e-02, -2.5581e-02, 4.4103e-03, 1.3129e-03, -6.6982e-04, 8.2904e-05),
    7: (-4.3052, -3.3118e-03, 2.4048e-02, -2.0242e-02, 8.5976e-03, -2.2355e-03, 4.118e-04, -2.7832e-05),
    8: (1.5341, -1.1167e-02, -5.408e-03, 4.9325e-04, -1.8069e-03, 1.544e-04, 4.1865e-04, -7.924e-05),
    9: (-50.0, -7.8251e-02, 6.5959e-02, -3.9078e-02, 1.4042e-02, -2.8544e-03, 2.3073e-04, 8.883e-06),
    10: (-24.914, -1.3936e-01, 1.3207e-01, -7.447e-02, 3.3551e-02, -1.0407e-02, 1.8464e-03, -1.3982e-04),
    11: (-18.747, -7.3602e-02, -5.9464e-03, 2.4388e-02, -1.2809e-02, 3.5994e-03, -5.0084e-04, 2.5693e-05),
    12: (3.6755, 7.0596e-02, -9.6064e-02, 5.9794e-02, -2.7626e-02, 8.0321e-03, -1.3266e-03, 9.2682e-05),
    13: (-1.0, 8.8705e-02, -3.9894e-02, 4.8039e-03, 9.0214e-04, -4.2237e-04, 6.2122e-05, -3.3596e-06),
    14: (0.0, -5.7697e-02, 9.8666e-03, -1.4711e-02, 6.5394e-03, -1.2754e-03, 1.1892e-04, -4.4003e-06),
    15: (-20.0, 1.0521e-02, -2.2081e-02, 3.1294e-03, 4.4537e-04, -1.5843e-04, 1.5536e-05, -5.3342e-07),
    16: (-12.163, -1.5848e-01, 7.1332e-02, -1.9746e-02, 3.2665e-03, -3.0793e-04, 1.529e-05, -3.1104e-07),
    17: (-7.1627, -7.4149e-02, 2.475e-02, -4.2144e-03, 3.0069e-04, 1.0423e-06, -1.2504e-06, 4.6955e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9523841B1/embodiment-10")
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
