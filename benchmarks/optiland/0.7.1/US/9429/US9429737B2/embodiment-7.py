"""US9429737B2/embodiment-7: miniature camera lens, 6 elements, 3.62 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.62 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.007, 0.359, (1.566, 61.1)),  # 1
    (-13.655, -0.002, None),
    (INF, 0.042, None),  # 3: stop
    (5.519, 0.33, (1.544, 55.9)),
    (6.617, 0.25, None),  # 5
    (-79.462, 0.371, (1.535, 56.3)),
    (-3.773, 0.261, None),
    (-0.879, 0.3, (1.64, 23.3)),
    (-2.271, 0.03, None),
    (1.419, 0.35, (1.535, 56.3)),  # 10
    (4.503, 0.315, None),
    (2.486, 1.091, (1.535, 56.3)),
    (1.733, 0.492, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.418, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.3465, -3.8058e-02, -1.9863e-03, -4.8107e-02, 5.6701e-02, -4.3625e-03, 0.0, 0.0),
    2: (-20.0, -2.1436e-01, 6.7641e-01, -1.3026e+00, 1.3894e+00, -5.8702e-01, 0.0, 0.0),
    4: (-4.3709, -2.7597e-01, 7.8498e-01, -1.4977e+00, 1.4234e+00, -6.8378e-01, 0.0, 0.0),
    5: (-37.876, -2.4235e-01, -1.0461e-02, -1.2417e-02, -2.9421e-01, 4.4774e-01, -2.1016e-01, 0.0),
    6: (3.0, -1.9167e-01, -1.3318e-01, -3.4296e-02, 2.3902e-01, -2.2172e-01, 1.8272e-01, 0.0),
    7: (1.4261, -1.5389e-01, -1.4618e-01, 3.7483e-02, 1.7933e-01, -1.7409e-01, 9.4812e-02, 0.0),
    8: (-3.6405, -3.7102e-01, 4.2762e-02, 5.6911e-01, -6.4186e-01, 4.6575e-01, -1.6204e-01, 0.0),
    9: (1.9833, -3.0475e-01, 3.1175e-01, 9.1448e-03, -9.969e-02, 8.9921e-02, -2.2821e-02, 0.0),
    10: (-10.26, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (3.0, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-20.0, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-2.7599, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429737B2/embodiment-7")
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
