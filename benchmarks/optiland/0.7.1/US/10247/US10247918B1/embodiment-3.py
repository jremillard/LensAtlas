"""US10247918B1/embodiment-3: miniature camera lens, 7 elements, 3.828 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.828 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (2.33, 0.22, (1.6613, 20.37)),
    (1.775, 0.025, None),
    (1.777, 0.622, (1.5352, 56.09)),
    (53.428, 0.446, None),  # 5
    (6.698, 0.35, (2.0018, 19.32)),
    (4.266, 0.113, None),
    (99.445, 0.293, (1.6613, 20.37)),
    (-15.378, 0.309, None),
    (-2.124, 0.681, (1.5352, 56.09)),  # 10
    (-0.922, 0.03, None),
    (9.865, 0.586, (1.5352, 56.09)),
    (2.845, 0.05, None),
    (1.987, 0.32, (1.6713, 19.24)),
    (1.03, 0.628, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.3293e-02, -1.7768e-02, 1.5485e-03, -5.3091e-02, 6.0507e-02, 1.0402e-02, -2.4082e-02),
    3: (-0.0020416, -1.8769e-02, -8.5215e-02, -4.5516e-03, -4.9186e-03, 4.24e-02, -7.2697e-03, -6.0558e-03),
    4: (0.127, -6.2917e-03, -1.0356e-01, 8.0082e-02, -5.1512e-02, -6.7751e-02, 1.2472e-01, -5.0094e-02),
    5: (0.0, -7.4538e-02, 5.1203e-02, -1.1119e-01, 1.0516e-01, 2.2714e-03, -9.1175e-02, 4.4788e-02),
    6: (-5.2694, -1.0329e-01, -4.1171e-02, 4.92e-02, -1.5646e-02, 3.6924e-04, 3.678e-04, 3.8218e-04),
    7: (1.1423, -7.011e-02, -2.1267e-02, 1.7383e-02, -2.0206e-03, -4.4377e-03, 2.1703e-04, 1.3409e-04),
    8: (8.5002, -3.201e-02, 3.4996e-02, -3.4408e-03, -2.2075e-02, 4.3545e-03, 8.1975e-03, -4.7305e-03),
    9: (-0.25527, -5.9835e-02, 3.2374e-02, -1.0163e-03, -1.8068e-04, 8.1782e-05, 5.435e-05, 1.9847e-05),
    10: (0.21411, 1.4319e-02, 1.4869e-02, -8.9884e-04, -1.9374e-03, 1.017e-03, 1.8614e-04, 8.3554e-05),
    11: (-2.759, -6.1828e-02, 3.3902e-02, -3.1251e-03, 4.1901e-04, 6.788e-05, -6.9401e-05, 2.0936e-05),
    12: (0.0, -1.8167e-02, 5.139e-04, 5.4244e-06, -5.6926e-05, -2.2818e-05, 2.3793e-06, 2.8876e-07),
    13: (-14.714, -1.2129e-02, -6.7704e-04, 9.4221e-05, -9.1617e-05, 5.4255e-06, 1.0398e-06, -1.1727e-07),
    14: (-5.2608, -4.0967e-02, 2.5373e-03, -5.9745e-05, 4.0859e-05, 1.7508e-06, -5.4238e-07, -2.585e-08),
    15: (-4.7147, -3.3439e-02, 3.5308e-03, -1.2368e-04, -1.1132e-05, 1.8064e-06, 1.573e-07, -3.1703e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247918B1/embodiment-3")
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
