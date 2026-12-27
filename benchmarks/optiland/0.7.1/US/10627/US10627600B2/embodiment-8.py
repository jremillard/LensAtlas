"""US10627600B2/embodiment-8: miniature camera lens, 7 elements, 4 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.04, 0.175, (1.614, 26)),  # 1
    (3.788, -0.002, None),
    (INF, 0.237, None),  # 3: stop
    (3.761, 0.671, (1.544, 56)),
    (-3.049, 0.018, None),  # 5
    (3.848, 0.285, (1.639, 23.2)),
    (2.01, 0.798, None),
    (8.279, 0.2, (1.669, 19.5)),
    (4.264, 0.143, None),
    (-7.603, 0.777, (1.544, 56)),  # 10
    (-1.438, 0.01, None),
    (4.512, 0.579, (1.566, 37.4)),
    (2.412, 0.662, None),
    (5.215, 0.331, (1.544, 56)),
    (1.641, 0.5, None),  # 15
    (INF, 0.08, (1.517, 64.2)),
    (INF, 0.243, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-14.446, -8.0094e-02, -4.4445e-02, 3.421e-02, -5.8821e-04, -2.3488e-03, 0.0, 0.0),
    2: (-27.001, -5.2229e-02, -1.0085e-01, 1.0305e-01, -3.3936e-02, 3.9765e-03, 0.0, 0.0),
    4: (4.907, -4.5638e-03, -4.8049e-02, 3.7247e-02, -1.1029e-02, 1.8266e-04, 0.0, 0.0),
    5: (-28.712, -7.1682e-02, 2.9158e-02, -1.7712e-02, 8.4948e-03, -1.9424e-03, 0.0, 0.0),
    6: (3.0934, -1.0077e-01, 3.5324e-03, 1.9291e-02, -1.3264e-02, 2.9749e-03, 0.0, 0.0),
    7: (0.2158, -1.484e-01, 8.4141e-02, -6.1118e-02, 2.9305e-02, -8.8624e-03, 1.1207e-03, 0.0),
    8: (23.149, -1.3034e-01, 6.3647e-02, -6.3149e-02, 3.7971e-02, -1.4059e-02, 2.2734e-03, 0.0),
    9: (1.0937, -1.9594e-01, 1.5678e-01, -1.2079e-01, 5.7319e-02, -1.6002e-02, 2.0063e-03, 0.0),
    10: (-9.2686, -1.2924e-01, 1.9629e-01, -1.5437e-01, 7.445e-02, -2.0954e-02, 3.2127e-03, -2.1201e-04),
    11: (-1.0032, 4.262e-02, -1.6439e-02, 7.1495e-03, -5.9939e-03, 4.5914e-03, -1.2499e-03, 1.0936e-04),
    12: (-55.195, 8.2733e-02, -1.0249e-01, 5.5305e-02, -2.0459e-02, 4.9302e-03, -7.2635e-04, 4.8473e-05),
    13: (-0.46645, -5.9411e-02, -4.9103e-03, 4.3102e-03, -1.2724e-03, 2.0483e-04, -1.6169e-05, 4.6913e-07),
    14: (-1.7607, -1.7923e-01, 4.8389e-02, -5.4427e-03, 1.8574e-04, 1.6226e-05, -1.6776e-06, 4.3599e-08),
    15: (-6.1983, -9.1098e-02, 2.4806e-02, -3.2818e-03, 2.159e-04, -5.6505e-06, -3.1175e-08, 2.5149e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627600B2/embodiment-8")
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
