"""US11675166B2/embodiment-2: miniature camera lens, 8 elements, 5.47 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.47 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2261, None),  # 1: stop
    (3.1388, 0.4, (1.546, 56.11)),
    (2.7302, 0.0937, None),
    (2.7152, 1.0133, (1.546, 56.11)),
    (-16.6244, 0.03, None),  # 5
    (3.0821, 0.32, (1.666, 20.4)),
    (2.0485, 0.6303, None),
    (-223.4926, 0.6426, (1.546, 56.11)),
    (-4.5424, 0.0645, None),
    (-3.3888, 0.35, (1.678, 19.25)),  # 10
    (-4.0797, 0.1242, None),
    (-1.9558, 0.45, (1.64, 23.84)),
    (-2.6597, 0.03, None),
    (2.1149, 0.4981, (1.546, 56.11)),
    (3.1027, 0.823, None),  # 15
    (3.0728, 0.4859, (1.536, 55.74)),
    (1.7775, 0.7172, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2109, -2.269e-02, -1.4233e-03, -3.7467e-03, 4.9532e-03, -4.1602e-03, 2.0379e-03, -5.5278e-04, 7.8091e-05, -4.5211e-06),
    3: (-6.7242, -1.0539e-02, -2.984e-02, 3.1055e-03, 1.5116e-02, -1.1941e-02, 4.6019e-03, -1.0205e-03, 1.248e-04, -6.5477e-06),
    4: (0.1244, -2.2063e-02, -1.3955e-02, -6.2462e-03, 1.8324e-02, -1.1328e-02, 3.639e-03, -6.9179e-04, 7.5844e-05, -3.807e-06),
    5: (0.995, 1.7903e-02, -1.4951e-02, 1.2428e-03, 5.369e-03, -4.3446e-03, 1.6623e-03, -3.4999e-04, 3.8852e-05, -1.7991e-06),
    6: (0.2977, -4.502e-02, 1.6679e-02, -2.807e-02, 3.3059e-02, -2.4153e-02, 1.0946e-02, -3.0201e-03, 4.6835e-04, -3.148e-05),
    7: (0.0102, -6.8137e-02, 3.7666e-02, -4.3678e-02, 4.3316e-02, -3.1189e-02, 1.4892e-02, -4.4729e-03, 7.6794e-04, -5.8134e-05),
    8: (-9.0486, -1.7977e-02, 8.517e-03, -1.1051e-02, 1.2861e-03, 8.7138e-03, -9.8551e-03, 4.9881e-03, -1.2525e-03, 1.2609e-04),
    9: (-0.0063, -2.4651e-03, -1.4993e-02, -6.1547e-02, 1.6243e-01, -1.71e-01, 0.0, 0.0, 0.0, 0.0),
    10: (-0.0019, 2.7238e-02, -6.9263e-02, 1.6195e-02, 1.0536e-01, -1.4707e-01, 9.113e-02, -3.0272e-02, 5.2485e-03, -3.7399e-04),
    11: (0.124, 3.2309e-02, -8.3149e-02, 7.1051e-02, -1.9428e-02, -6.4827e-03, 6.0497e-03, -1.7688e-03, 2.4303e-04, -1.3254e-05),
    12: (-1.0, 1.1381e-01, -1.1337e-01, 6.6662e-02, -1.1103e-02, -8.5701e-03, 5.918e-03, -1.6073e-03, 2.1091e-04, -1.1019e-05),
    13: (0.1127, 3.6572e-02, -3.1398e-02, 2.4086e-02, -1.1222e-02, 2.9497e-03, -1.7821e-04, -8.674e-05, 1.8653e-05, -1.1128e-06),
    14: (-0.9946, -3.5552e-02, 4.5901e-03, -3.1854e-03, 4.0059e-04, 2.0033e-04, -8.2601e-05, 1.2381e-05, -8.1248e-07, 1.8437e-08),
    15: (-1.0, 1.268e-02, -1.1458e-02, -1.2454e-03, 1.7891e-03, -5.6033e-04, 9.4785e-05, -9.4114e-06, 5.1511e-07, -1.1961e-08),
    16: (-0.7452, -1.2508e-01, 3.3801e-02, -8.5228e-03, 1.9803e-03, -3.2472e-04, 3.3718e-05, -2.1131e-06, 7.3228e-08, -1.0815e-09),
    17: (-1.0, -1.3296e-01, 4.3031e-02, -1.2102e-02, 2.5069e-03, -3.5767e-04, 3.3967e-05, -2.0398e-06, 6.9693e-08, -1.0273e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11675166B2/embodiment-2")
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
