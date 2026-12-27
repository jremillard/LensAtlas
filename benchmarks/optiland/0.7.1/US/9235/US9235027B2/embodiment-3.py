"""US9235027B2/embodiment-3: miniature camera lens, 6 elements, 3.83 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.83 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.301, None),  # 1: stop
    (1.744, 0.552, (1.55, 56.5)),
    (-30.797, 0.034, None),
    (2.705, 0.249, (1.64, 23.3)),
    (1.382, 0.356, None),  # 5
    (10.917, 0.811, (1.544, 55.9)),
    (-4.076, 0.244, None),
    (-0.957, 0.3, (1.64, 23.3)),
    (-1.309, 0.03, None),
    (1.863, 0.56, (1.535, 55.7)),  # 10
    (6.002, 0.58, None),
    (-2.8, 0.33, (1.535, 55.7)),
    (7.304, 0.31, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.287, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.012471, 1.0626e-02, 1.1386e-02, -3.1769e-02, 4.6249e-02, -1.604e-02, 2.3826e-03, -2.887e-03),
    3: (-23.925, -3.3713e-02, 2.2789e-01, -3.1487e-01, 1.9647e-01, -3.9034e-02, -2.7248e-03, -8.6929e-03),
    4: (-29.977, -5.4545e-02, 1.7714e-01, -1.605e-01, 2.2227e-02, -6.986e-03, 1.9573e-02, -1.1558e-02),
    5: (-4.0376, -5.1317e-02, 1.8152e-01, -1.0567e-01, -1.9214e-03, 1.4849e-02, 8.2846e-03, -1.7637e-03),
    6: (-1.0, -5.3871e-02, 3.4529e-02, -6.9181e-02, 6.9946e-02, -1.0471e-02, 2.2821e-02, -1.6101e-02),
    7: (2.3097, -4.8779e-02, 5.5212e-02, -1.5288e-01, 2.4156e-01, -2.2763e-01, 1.2623e-01, -2.74e-02),
    8: (-3.7292, 1.396e-02, 1.9242e-02, 5.735e-03, -3.0372e-03, 1.4568e-03, 1.0933e-03, -8.674e-04),
    9: (-1.1747, 9.5637e-02, -1.0437e-02, 1.9017e-02, -5.4765e-03, -7.8247e-04, 1.4187e-04, 0.0),
    10: (-16.218, 3.1677e-02, -1.3835e-01, 1.1872e-01, -6.1655e-02, 1.7418e-02, -2.4339e-03, 1.3175e-04),
    11: (-0.21825, 2.5805e-02, -1.2044e-01, 8.6616e-02, -3.5345e-02, 8.7053e-03, -1.2189e-03, 7.3565e-05),
    12: (0.47677, -1.3284e-02, -6.7111e-02, 6.1454e-02, -2.1059e-02, 3.6592e-03, -3.1494e-04, 1.0517e-05),
    13: (2.3516, -8.2708e-02, -9.9192e-03, 2.5314e-02, -1.1139e-02, 2.2758e-03, -2.25e-04, 8.6751e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235027B2/embodiment-3")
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
