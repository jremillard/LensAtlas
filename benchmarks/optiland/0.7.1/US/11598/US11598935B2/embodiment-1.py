"""US11598935B2/embodiment-1: miniature camera lens, 9 elements, 3.52 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.52 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-17.296, 0.528, (1.515, 56.6)),  # 1: stop
    (3.584, 1.605, None),
    (2.31, 0.988, (1.591, 31.4)),
    (3.143, 0.599, None),
    (7.121, 0.488, (1.544, 56)),  # 5
    (48.773, 0.032, None),
    (157.255, 0.25, (1.686, 18.4)),
    (13.129, 0.046, None),
    (11.462, 1.06, (1.544, 56)),
    (-3.888, 0.436, None),  # 10
    (7.096, 0.712, (1.544, 56)),
    (-11.127, 0.265, None),
    (-2.56, 0.306, (1.656, 21.3)),
    (-7.892, 0.432, None),
    (3.578, 0.935, (1.544, 56)),  # 15
    (-5.366, 0.363, None),
    (2.74, 0.42, (1.534, 55.9)),
    (1.277, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.331, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-99.0, 3.7972e-03, -7.0074e-05, -2.0921e-05, 3.3467e-06, -2.593e-07, 1.232e-08, -3.653e-10, 6.257e-12, -4.7681e-14, 0.0, 0.0),
    2: (-0.3128, -1.2114e-03, 9.1465e-04, -2.024e-04, 5.2806e-05, -1.3865e-05, 2.3529e-06, -2.1401e-07, 9.2416e-09, -1.4467e-10, 0.0, 0.0),
    3: (0.025641, -4.8821e-04, 5.1027e-03, -6.4883e-03, 9.1445e-03, -7.6884e-03, 4.0589e-03, -1.2938e-03, 2.2987e-04, -1.7459e-05, 0.0, 0.0),
    4: (3.049, 1.9813e-02, 2.2066e-02, -6.0807e-02, 1.5368e-01, -2.2827e-01, 2.1157e-01, -1.1735e-01, 3.5856e-02, -4.6086e-03, 0.0, 0.0),
    5: (-3.4664, 2.1922e-03, 6.1279e-03, -3.3035e-02, 7.316e-02, -1.0508e-01, 9.6858e-02, -5.6316e-02, 1.8913e-02, -2.8505e-03, 0.0, 0.0),
    6: (-1.0, 7.273e-03, -6.8161e-02, 1.4585e-01, -2.213e-01, 2.3787e-01, -1.7967e-01, 8.7935e-02, -2.4243e-02, 2.7606e-03, 0.0, 0.0),
    7: (-1.0, 3.5007e-03, -5.7645e-02, 1.2029e-01, -1.5466e-01, 1.4263e-01, -9.8994e-02, 4.756e-02, -1.3287e-02, 1.5608e-03, 0.0, 0.0),
    8: (-34.484, 5.6641e-03, -3.183e-02, 6.4224e-02, -6.6729e-02, 4.2162e-02, -1.6552e-02, 3.7884e-03, -4.1705e-04, 1.05e-05, 0.0, 0.0),
    9: (-4.9698, 4.9173e-03, -2.2288e-02, 3.6668e-02, -3.3999e-02, 1.9305e-02, -6.4302e-03, 1.1504e-03, -8.0193e-05, -1.3794e-06, 0.0, 0.0),
    10: (-11.561, -6.6966e-02, 3.0288e-02, -3.8723e-02, 4.0354e-02, -3.0599e-02, 1.5874e-02, -5.2679e-03, 1.0024e-03, -8.157e-05, 0.0, 0.0),
    11: (-11.612, -3.7127e-02, 1.3692e-02, -1.0854e-02, 3.7636e-03, -1.0013e-03, 3.7458e-04, -1.5521e-04, 3.6362e-05, -3.236e-06, 0.0, 0.0),
    12: (-90.0, -2.2332e-02, -2.1752e-02, 3.6772e-02, -3.0695e-02, 1.4829e-02, -4.5274e-03, 8.6484e-04, -9.405e-05, 4.4247e-06, 0.0, 0.0),
    13: (-3.0734, -1.5108e-02, -2.8846e-02, 4.954e-02, -3.4386e-02, 1.371e-02, -3.4824e-03, 5.6491e-04, -5.3446e-05, 2.199e-06, 0.0, 0.0),
    14: (1.1558, -2.1285e-02, -1.1254e-03, 1.0165e-02, -5.2739e-03, 1.3573e-03, -2.0344e-04, 1.8047e-05, -8.8221e-07, 1.8406e-08, 0.0, 0.0),
    15: (-3.2766, 1.9428e-02, -8.698e-03, 1.4585e-03, -9.764e-05, -7.7868e-06, 1.9068e-06, -1.3846e-07, 4.5588e-09, -5.7917e-11, 0.0, 0.0),
    16: (-58.253, 9.7015e-02, -3.6627e-02, 8.3603e-03, -1.2743e-03, 1.2907e-04, -8.5012e-06, 3.4712e-07, -7.9326e-09, 7.7227e-11, 0.0, 0.0),
    17: (-1.2174, -6.8284e-03, -3.1458e-02, 1.5462e-02, -3.8108e-03, 5.7478e-04, -5.6382e-05, 3.6674e-06, -1.5692e-07, 4.243e-09, -6.5683e-11, 4.4333e-13),
    18: (-2.8796, -2.3656e-02, -5.7674e-03, 3.681e-03, -7.8844e-04, 9.0872e-05, -6.146e-06, 2.4194e-07, -4.835e-09, 1.4323e-11, 1.133e-12, -1.4261e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-1")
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
