"""USRE46711E/embodiment-9: miniature camera lens, 7 elements, 5.19 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.19 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.01666, 0.778, (1.53, 55.8)),  # 1
    (15.1316, 0.073, None),
    (INF, 0.03, None),  # 3: stop
    (6.8707, 0.24, (1.65, 21.4)),
    (3.4365, 0.396, None),  # 5
    (-11.2874, 0.443, (1.53, 55.8)),
    (-5.3092, 0.131, None),
    (-75.949, 0.275, (1.614, 25.6)),
    (23.276, 0.512, None),
    (-1.50746, 0.306, (1.583, 30.2)),  # 10
    (-1.77093, 0.09, None),
    (5.383, 0.64, (1.53, 55.8)),
    (-3.6381, 0.58, None),
    (-5.5259, 0.46, (1.514, 56.8)),
    (2.70466, 0.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.574, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.706581, -5.20571e-03, -1.43494e-02, 2.44478e-02, -2.85733e-02, 1.5365e-02, -3.67572e-03),
    2: (1.43308, -4.45093e-02, 5.06872e-02, -2.98149e-02, 4.01557e-03, 2.22862e-03, -7.58506e-04),
    4: (-17.0988, -9.8387e-02, 1.09598e-01, -5.98233e-02, 7.18376e-03, 1.169e-02, -4.15965e-03),
    5: (-6.76507, -5.123e-02, 6.89375e-02, -3.70644e-02, 1.10013e-02, 6.9525e-04, 1.09866e-03),
    6: (-50.0, -2.97615e-02, -1.00827e-02, -4.95992e-04, -1.06053e-02, 5.81239e-03, -1.3734e-08),
    7: (-3.60203, -5.9824e-02, 1.66271e-02, -1.72316e-02, 1.09129e-03, 2.17693e-03, -2.13849e-04),
    8: (3.0, -1.3976e-01, -5.04354e-03, 7.79298e-03, 1.30186e-03, -2.58667e-04, 3.54222e-04),
    9: (0.600756, -7.64183e-02, -2.27892e-02, 1.09834e-02, 8.03602e-04, -4.5979e-04, 1.04242e-04),
    10: (-1.33044, 1.60132e-01, -1.65334e-01, 8.79958e-02, -4.25563e-02, 1.38851e-02, -1.79214e-03),
    11: (-1.94664, 1.88715e-02, -4.82161e-02, 2.72834e-02, -1.16685e-02, 2.87178e-03, -1.95884e-04),
    12: (-31.6527, -7.21293e-02, 2.94689e-02, -7.19999e-03, 8.26684e-04, -1.98203e-04, 2.72684e-05),
    13: (-13.2837, -7.6992e-03, -8.05827e-03, 9.5559e-03, -3.64828e-03, 5.79269e-04, -3.34003e-05),
    14: (-20.0, -4.22026e-02, 7.35719e-03, -2.91687e-04, -1.57467e-05, 8.72367e-07, 1.39566e-08),
    15: (-10.2392, -2.47789e-02, 3.72634e-03, -5.55536e-04, 5.20424e-05, -3.10945e-06, 9.28903e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46711E/embodiment-9")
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
