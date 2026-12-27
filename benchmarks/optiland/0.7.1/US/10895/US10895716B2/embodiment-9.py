"""US10895716B2/embodiment-9: wide-angle lens, 6 elements, 1.68 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.68 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.77, 0.515, (1.594, 26)),  # 1
    (1.713, 0.593, None),
    (2.633, 0.424, (1.649, 18.4)),
    (2.353, 0.391, None),
    (INF, -0.064, None),  # 5: stop
    (2.72, 0.794, (1.594, 26)),
    (-3.084, 0.081, None),
    (2.374, 0.851, (1.55, 58)),
    (-0.982, 0.065, None),
    (-0.657, 0.437, (1.649, 18.4)),  # 10
    (-2.81, 0.016, None),
    (INF, 0.348, None),
    (1.055, 0.542, (1.649, 18.4)),
    (1.336, 0.6, None),
    (INF, 0.145, (1.508, 64.2)),  # 15
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (8.6927, 1.0283e-01, -4.6942e-02, 1.8342e-02, -4.854e-03, 7.8906e-04, -7.1711e-05, 2.8761e-06, 0.0),
    2: (0.68798, 6.4023e-02, -2.3238e-03, 1.557e-01, -4.0974e-01, 5.2302e-01, -2.8424e-01, 4.7388e-02, 0.0),
    3: (-3.2967, -3.5044e-02, 1.4503e-01, -1.0477e-01, -1.3183e-02, -5.3801e-03, 1.1758e-02, 0.0, 0.0),
    4: (-2.0743, 1.3011e-01, 5.2304e-01, -1.5043e+00, 4.7934e+00, -8.7912e+00, 7.9986e+00, 0.0, 0.0),
    6: (13.169, -8.111e-03, -1.6987e-01, 4.4627e-01, -1.0195e+00, 0.0, 0.0, 0.0, 0.0),
    7: (-4.8748, -7.2605e-01, 1.6545e+00, -3.2146e+00, 3.9908e+00, -1.8218e+00, 0.0, 0.0, 0.0),
    8: (-73.511, -1.8143e-01, -7.5056e-01, 3.0578e+00, -6.8206e+00, 7.5952e+00, -3.161e+00, 0.0, 0.0),
    9: (-0.95087, 4.1435e-01, -2.772e+00, 6.8933e+00, -9.1535e+00, 6.4833e+00, -2.238e+00, 3.0895e-01, 0.0),
    10: (-0.89051, 9.2614e-01, -2.9142e+00, 7.6849e+00, -1.2201e+01, 1.1135e+01, -5.4739e+00, 1.1279e+00, 0.0),
    11: (-2.6151, -1.1083e-01, 7.3626e-01, -1.0174e+00, 7.3931e-01, -3.1141e-01, 7.1868e-02, -7.0387e-03, 0.0),
    13: (-5.3987, -3.5819e-02, -1.9192e-02, 6.6012e-03, -2.0373e-03, 1.5226e-03, -5.3671e-04, 8.191e-05, -4.6453e-06),
    14: (-5.4528, 2.8106e-02, -6.233e-02, 3.5502e-02, -1.1981e-02, 2.5478e-03, -3.3579e-04, 2.4817e-05, -7.7255e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-9")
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
