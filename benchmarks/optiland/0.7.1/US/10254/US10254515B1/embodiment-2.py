"""US10254515B1/embodiment-2: miniature camera lens, 7 elements, 3.906 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.906 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.095, None),  # 1: stop
    (1.238, 0.21, (1.6509, 21.52)),
    (0.994, 0.175, None),
    (1.706, 0.478, (1.5352, 56.09)),
    (9.536, 0.255, None),  # 5
    (3.567, 0.526, (1.5352, 56.09)),
    (9.276, 0.403, None),
    (-2.925, 0.576, (1.8211, 24.06)),
    (-5.157, 0.18, None),
    (-3.081, 0.511, (1.5352, 56.09)),  # 10
    (-1.031, 0.03, None),
    (4.135, 0.342, (1.8208, 42.71)),
    (2.938, 0.05, None),
    (1.503, 0.28, (1.6509, 21.52)),
    (0.85, 0.778, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7577, -3.3899e-02, -3.7892e-02, -1.1236e-02, -6.5437e-02, 6.1294e-02, 1.0623e-02, -3.1633e-02),
    3: (-1.7934, -4.243e-03, -9.686e-02, 2.5274e-02, 5.217e-03, -8.4979e-02, -5.1343e-02, 7.4153e-02),
    4: (-0.67428, -2.4649e-02, -6.8069e-03, 1.2469e-01, 8.7005e-03, -8.0778e-02, 3.4522e-02, 5.0675e-03),
    5: (0.0, -1.101e-01, 8.4869e-02, -2.2287e-02, 1.9076e-01, -1.2674e-02, -3.4484e-02, 7.4445e-02),
    6: (-0.30451, -1.0251e-01, -4.7662e-02, 9.7941e-02, -3.3251e-02, 9.7199e-03, 1.6034e-03, 3.3051e-03),
    7: (0.0, -4.5039e-02, -7.1619e-02, 3.7668e-02, -3.3024e-03, -6.8626e-04, 4.6233e-04, -8.6198e-04),
    8: (0.59376, -4.5559e-02, -6.1016e-03, 2.3648e-02, -1.0196e-02, 6.8482e-03, 7.007e-03, -5.2614e-03),
    9: (0.033929, -6.8995e-02, 4.3371e-02, -1.2909e-02, 4.99e-03, 1.5166e-04, -1.9833e-03, 1.0435e-03),
    10: (-0.61542, 1.6167e-02, 2.2293e-02, -3.8598e-03, -2.3725e-03, -7.2634e-04, 9.8766e-05, 1.8442e-04),
    11: (-4.1388, -3.008e-02, 3.9615e-02, -6.001e-03, -6.8764e-04, -1.2457e-04, 2.7113e-05, 1.4352e-05),
    12: (0.0, -2.9568e-02, 6.9272e-04, 2.8669e-04, 2.0313e-05, -7.717e-06, -6.8539e-09, 0.0),
    13: (-2.9655, -1.7811e-02, -2.4057e-03, 5.8178e-04, -8.157e-05, -8.6498e-07, 5.4393e-07, 6.3251e-08),
    14: (-4.1497, -4.0445e-02, 3.8062e-03, -3.2661e-04, 6.3435e-06, 3.4846e-06, 4.9961e-09, 1.1096e-09),
    15: (-4.2853, -3.5762e-02, 3.3653e-03, 4.8487e-05, -1.0728e-05, -3.1274e-07, -4.2051e-08, -1.5051e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10254515B1/embodiment-2")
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
