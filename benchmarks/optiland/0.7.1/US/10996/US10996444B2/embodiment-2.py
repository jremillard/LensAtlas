"""US10996444B2/embodiment-2: wide-angle lens, 8 elements, 1.34 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.34 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.566, 1.354, (1.603, 60.7)),  # 1
    (4.815, 1.58, None),
    (43.246, 0.663, (1.544, 56)),
    (1.324, 1.249, None),
    (-2.504, 0.6, (1.669, 19.5)),  # 5
    (10.391, 0.259, None),
    (1.852, 0.916, (1.614, 26)),
    (-5.708, 0.14, None),
    (INF, 0.12, None),  # 9: stop
    (1.984, 0.615, (1.669, 19.5)),  # 10
    (1.568, 0.066, None),
    (1.843, 1.412, (1.534, 55.9)),
    (-0.67, 0.02, (1.55, 43.9)),
    (-0.693, 0.556, (1.639, 23.5)),
    (-2.113, 0.724, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.2, None),
    (INF, 0.35, (1.517, 64.2)),
    (INF, 0.968, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.2108, 4.109e-04, -3.6809e-05, 1.3639e-06, -1.3635e-08, -1.177e-10, -1.6687e-14),
    2: (-0.75862, -1.0023e-04, -4.0647e-05, -1.8055e-06, 7.4153e-08, 4.42e-12, 1.5202e-12),
    3: (88.801, -4.699e-03, 4.2953e-04, 1.5655e-04, -3.2292e-05, 2.5589e-06, -8.1057e-08),
    4: (-0.17516, -4.8176e-02, -1.344e-02, -1.1023e-02, 1.4443e-02, -1.0822e-02, 2.9562e-03),
    5: (-14.551, -2.4352e-01, 1.2062e-01, 6.8572e-02, -1.3335e-01, 8.0517e-02, -1.9458e-02),
    6: (89.766, -1.9792e-01, 2.0321e-01, -7.364e-02, -2.0599e-02, 1.2561e-02, 0.0),
    7: (-1.1602, -1.2022e-01, 1.1214e-01, -4.6098e-02, -2.212e-02, 2.0761e-02, 0.0),
    8: (33.751, -1.0856e-01, 2.0715e-01, -2.0147e-01, 1.4749e-01, -2.1974e-02, 0.0),
    10: (-1.6149, -1.3474e-01, 1.99e-01, -7.2687e-02, -3.0562e-02, 3.5852e-02, 0.0),
    11: (-0.80881, -2.1647e-01, 4.6359e-01, -9.8581e-01, 2.1931e+00, -2.5037e+00, 1.0681e+00),
    12: (-12.212, 4.6813e-02, 3.4845e-02, -3.7264e-01, 1.298e+00, -1.57e+00, 6.3433e-01),
    13: (-0.82198, 2.2477e+00, -2.4951e+01, 9.7016e+01, -1.7866e+02, 1.5512e+02, -5.1266e+01),
    14: (-0.58201, -4.632e-01, 4.1988e+00, -1.6785e+01, 3.1011e+01, -2.674e+01, 8.5365e+00),
    15: (0.0064874, 3.5635e-02, -3.4681e-02, 5.5288e-02, -4.5793e-02, 1.8103e-02, -2.8133e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 8: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10996444B2/embodiment-2")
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
