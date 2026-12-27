"""US10310227B2/embodiment-3: miniature camera lens, 7 elements, 3.85 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.85 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.466, 0.485, (1.545, 56)),  # 1
    (11.739, 0.055, None),
    (INF, 0.035, None),  # 3: stop
    (2.463, 0.2, (1.66, 20.4)),
    (1.569, 0.165, None),  # 5
    (2.585, 0.57, (1.544, 55.9)),
    (30.477, 0.0, None),
    (INF, 0.348, None),
    (19.215, 0.213, (1.639, 23.5)),
    (23.376, 0.387, None),  # 10
    (-22.622, 0.639, (1.544, 55.9)),
    (-2.167, 0.05, None),
    (3.212, 0.2, (1.66, 20.4)),
    (2.15, 0.731, None),
    (-15.396, 0.205, (1.544, 55.9)),  # 15
    (1.996, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.1299, 5.4344e-03, 6.1128e-03, -3.0929e-02, 3.2673e-02, -1.9719e-02, 6.3181e-03, -9.0269e-04, 0.0, 0.0),
    2: (-5.511, 2.3927e-02, -4.3516e-02, 9.2719e-03, 2.4263e-02, -2.667e-02, 1.0658e-02, -1.6122e-03, 0.0, 0.0),
    4: (-0.4, -7.7535e-02, 5.7989e-02, -1.4777e-01, 2.2598e-01, -1.8513e-01, 7.6346e-02, -1.2605e-02, 0.0, 0.0),
    5: (-0.6, -1.2341e-01, 1.2897e-01, -2.3812e-01, 3.2952e-01, -2.7793e-01, 1.2367e-01, -2.2311e-02, 0.0, 0.0),
    6: (-5.838, 2.8566e-02, 5.576e-02, -1.3179e-01, 1.9867e-01, -1.6962e-01, 7.6681e-02, -1.4424e-02, 0.0, 0.0),
    7: (-57.411, -3.1449e-02, -4.81e-03, 4.6571e-02, -8.7226e-02, 8.6513e-02, -4.2651e-02, 7.9044e-03, 0.0, 0.0),
    9: (-6.0793, -1.5608e-01, 2.2789e-02, -4.254e-02, 3.9499e-02, 1.5062e-02, -2.8113e-02, 8.6023e-03, 0.0, 0.0),
    10: (-0.0000000000020529, -1.3799e-01, -9.3425e-03, 1.7057e-02, -6.0815e-02, 1.3627e-01, -1.2328e-01, 5.1666e-02, -8.4412e-03, 0.0),
    11: (-46.232, -6.3955e-03, 1.0541e-01, -5.9101e-01, 1.2384e+00, -1.6894e+00, 1.5129e+00, -8.6815e-01, 2.9226e-01, -4.4842e-02),
    12: (-10.316, 2.0224e-01, -7.2957e-01, 1.4956e+00, -2.1872e+00, 2.156e+00, -1.4073e+00, 5.8133e-01, -1.3707e-01, 1.3984e-02),
    13: (-36.614, 2.5065e-01, -8.1289e-01, 1.3205e+00, -1.6015e+00, 1.3859e+00, -8.2054e-01, 3.109e-01, -6.6944e-02, 6.1546e-03),
    14: (-5.5111, -4.8249e-02, -2.3317e-02, -1.0534e-01, 2.1694e-01, -1.9799e-01, 1.0104e-01, -2.9316e-02, 4.496e-03, -2.8227e-04),
    15: (-89.973, -4.066e-01, 4.1443e-01, -4.3158e-01, 3.1081e-01, -1.3927e-01, 3.9067e-02, -6.7218e-03, 6.5045e-04, -2.7146e-05),
    16: (-19.377, -1.5006e-01, 1.0136e-01, -6.4703e-02, 2.8867e-02, -7.7727e-03, 1.1819e-03, -8.9858e-05, 2.0444e-06, 6.3719e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310227B2/embodiment-3")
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
