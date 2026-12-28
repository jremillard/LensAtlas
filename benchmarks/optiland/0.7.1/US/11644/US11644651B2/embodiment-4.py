"""US11644651B2/embodiment-4: miniature camera lens, 8 elements, 8.5 mm, f/3.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 8.5 / 3.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.558, None),  # 1
    (6.038, 1.5, (1.66, 20.4)),
    (-11.165, 0.356, None),
    (-10.929, 0.57, (1.587, 28.3)),
    (2.191, 4.292, None),  # 5
    (3.049, 0.83, (1.544, 56)),
    (-10.888, 0.008, None),
    (INF, 0.022, None),  # 8: stop
    (-29.922, 0.32, (1.639, 23.5)),
    (5.331, 0.137, None),  # 10
    (7.891, 0.95, (1.544, 56)),
    (-13.378, 3.265, None),
    (-7.765, 0.47, (1.669, 19.5)),
    (-5.661, 0.2, None),
    (-2.755, 0.354, (1.587, 28.3)),  # 15
    (-9.509, 1.553, None),
    (15.278, 0.8, (1.669, 19.5)),
    (-9.589, 0.32, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.818, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.78725, 3.2885e-03, -4.0734e-04, 4.9553e-05, 1.1379e-04, -3.3641e-05, 3.4122e-06),
    3: (8.7599, 1.7147e-02, -1.0704e-02, 5.1108e-03, -7.9195e-04, -9.6334e-05, 3.2229e-05),
    4: (28.663, -3.2989e-02, 4.7263e-04, 1.0262e-02, -5.7494e-03, 1.3352e-03, -1.1281e-04),
    5: (-6.714, 5.6106e-04, -6.6138e-03, 9.3225e-03, -5.5512e-03, 1.5662e-03, -1.7186e-04),
    6: (-13.027, 4.3692e-02, -2.4331e-02, 1.0378e-02, -2.6001e-03, 4.0337e-04, -4.5958e-05),
    7: (0.0, -9.2015e-03, 1.6921e-02, -4.2833e-03, 7.7378e-04, -4.3163e-04, 6.6604e-05),
    9: (0.0, 2.4982e-02, 7.4874e-03, -3.3254e-03, -4.4972e-04, 1.4844e-04, 0.0),
    10: (0.0, 1.171e-02, 3.1586e-02, -2.1853e-02, 6.129e-03, -7.9767e-04, 0.0),
    11: (0.0, -1.7477e-02, 4.3656e-02, -1.9996e-02, 5.2342e-03, -7.251e-04, 0.0),
    12: (0.0, 4.9016e-03, 5.4514e-03, -1.0043e-03, 6.4769e-04, -9.9915e-05, 0.0),
    13: (14.141, 1.6487e-02, -9.8428e-03, 4.8389e-03, -2.9323e-03, 1.1323e-03, -1.3316e-04),
    14: (0.0, 1.0667e-02, -2.1758e-02, 6.6673e-03, 2.1829e-03, -1.6875e-03, 2.9059e-04),
    15: (0.0, 2.3759e-02, -2.5781e-02, 2.5322e-02, -7.8571e-03, 3.7176e-04, 1.2492e-04),
    16: (-5.7175, 1.6517e-02, -8.1244e-03, 1.3335e-02, -6.7096e-03, 1.3919e-03, -1.0693e-04),
    17: (-15.404, 1.0135e-02, -3.9061e-03, 1.2967e-03, -3.4694e-04, 5.072e-05, -3.1506e-06),
    18: (0.0, 1.1368e-02, -3.5771e-03, 1.0598e-03, -2.8558e-04, 4.1542e-05, -2.5153e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11644651B2/embodiment-4")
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
