"""US10151902B1/embodiment-3: miniature camera lens, 7 elements, 3.997 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.997 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.155, 0.18, (1.7225, 29.23)),
    (0.911, 0.27, None),
    (2.19, 0.611, (1.5445, 55.99)),
    (-10.244, 0.03, None),  # 5
    (8.139, 0.304, (1.6713, 19.24)),
    (5.647, 0.309, None),
    (14.14, 0.469, (1.6713, 19.24)),
    (4.703, 0.351, None),
    (-15.581, 1.049, (1.755, 51.16)),  # 10
    (-1.27, 0.02, None),
    (9.232, 0.302, (1.5352, 56.12)),
    (3.638, 0.1, None),
    (4.439, 0.241, (1.5352, 56.12)),
    (1.113, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.672, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.0275, -3.4709e-02, -1.6216e-02, 8.3911e-03, 2.7777e-04, -1.4017e-02, 1.9452e-03, 0.0),
    3: (-2.0714, 1.4761e-02, -9.033e-03, -1.1635e-02, 1.4596e-02, 2.9549e-02, -2.154e-02, 0.0),
    4: (-4.2735, -2.1561e-02, -2.3419e-02, 2.4022e-02, 2.0415e-03, -2.8786e-02, 4.0099e-02, 0.0),
    5: (69.36, -9.4237e-02, 1.6683e-03, -7.2605e-03, 1.0094e-02, -9.1795e-04, -1.957e-02, 1.137e-02),
    6: (0.0, 2.1932e-02, 5.544e-03, 4.5738e-03, -6.2573e-03, 6.2992e-05, 2.3497e-03, -2.5284e-03),
    7: (0.0, 6.3795e-03, -1.3086e-02, 2.6038e-03, 2.0991e-03, -6.0757e-03, -2.8568e-03, 3.5028e-03),
    8: (-344.43, -1.2598e-01, -1.4065e-02, -5.617e-03, 1.2114e-02, 8.4198e-03, 2.4639e-03, -3.2387e-03),
    9: (9.2271, -8.0009e-02, 4.9426e-03, 1.8394e-03, -1.889e-04, 1.0013e-03, 0.0, 0.0),
    10: (7.7591, -4.2001e-03, 1.5307e-02, -7.5787e-03, 2.407e-04, 3.025e-04, 0.0, 0.0),
    11: (-4.8697, -5.6474e-02, 2.2732e-02, -2.9662e-03, -1.8787e-04, 0.0, 0.0, 0.0),
    12: (12.332, -1.4804e-02, 1.7262e-03, 2.7779e-05, -7.8797e-05, 0.0, 0.0, 0.0),
    13: (-2.1376, -3.0907e-03, -1.5918e-04, -1.5145e-05, 2.1474e-06, 0.0, 0.0, 0.0),
    14: (-0.11119, 1.1295e-03, -1.5674e-04, 2.8496e-06, -2.3233e-06, 0.0, 0.0, 0.0),
    15: (-5.6339, -6.1925e-03, 2.3394e-03, -2.2964e-04, 3.9136e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10151902B1/embodiment-3")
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
