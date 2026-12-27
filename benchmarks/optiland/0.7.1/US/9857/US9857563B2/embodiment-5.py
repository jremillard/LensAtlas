"""US9857563B2/embodiment-5: miniature camera lens, 6 elements, 6.03 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.03 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.536, None),  # 1: stop
    (1.441, 0.786, (1.544, 55.9)),
    (-11.219, 0.123, None),
    (-5.496, 0.22, (1.66, 20.4)),
    (18.897, 0.318, None),  # 5
    (-7.644, 0.22, (1.639, 23.3)),
    (6.581, 0.342, None),
    (-17.38, 0.348, (1.66, 20.4)),
    (-4.192, 0.043, None),
    (-3.652, 0.24, (1.544, 55.9)),  # 10
    (-15.019, 0.27, None),
    (INF, 0.993, None),
    (-3.648, 0.666, (1.544, 55.9)),
    (-100.0, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.3797, 1.5197e-02, -5.2162e-03, 1.7813e-02, -1.5112e-02, 4.9246e-03, 0.0, 0.0),
    3: (47.788, 1.5368e-01, -2.9244e-01, 2.8322e-01, -1.3528e-01, 2.5964e-02, 0.0, 0.0),
    4: (-89.66, 3.5394e-01, -8.5848e-01, 1.236e+00, -1.1167e+00, 5.9986e-01, -1.5592e-01, 0.0),
    5: (15.295, 3.6785e-01, -7.1934e-01, 9.4009e-01, -3.9508e-01, -4.1336e-01, 2.5969e-01, 0.0),
    6: (23.943, 3.262e-02, 1.9951e-01, -7.235e-01, 3.3441e+00, -7.7716e+00, 8.2903e+00, -3.6753e+00),
    7: (-11.188, -7.1469e-02, 2.0823e-01, 2.4484e-01, -4.0878e-01, 8.5258e-02, 0.0, 0.0),
    8: (-61.907, -1.1057e-01, -5.3436e-01, 1.5763e+00, -2.4444e+00, 1.4109e+00, 0.0, 0.0),
    9: (-89.215, -2.3091e-01, -8.8783e-01, 4.6774e+00, -9.644e+00, 9.738e+00, -4.8655e+00, 1.0317e+00),
    10: (9.2826, -2.8343e-01, -4.2018e-01, 5.1135e+00, -1.2125e+01, 1.3293e+01, -7.0505e+00, 1.4746e+00),
    11: (81.689, -2.2854e-01, 6.8713e-01, -8.242e-01, 5.9492e-01, -2.7674e-01, 7.799e-02, -1.0271e-02),
    13: (-40.579, -2.4705e-01, 2.1587e-01, -1.0934e-01, 3.6599e-02, -7.8216e-03, 9.6675e-04, -5.219e-05),
    14: (-35.329, -1.8495e-01, 1.0248e-01, -3.1473e-02, 3.9228e-03, 3.7195e-04, -1.7925e-04, 1.6845e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857563B2/embodiment-5")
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
