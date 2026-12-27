"""US10942335B2/embodiment-2: wide-angle lens, 7 elements, 3.71 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.71 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.547, 0.399, (1.545, 56.1)),  # 1
    (5.056, 0.115, None),
    (INF, 0.158, None),  # 3: stop
    (31.769, 0.563, (1.544, 56)),
    (-1.844, -0.295, None),  # 5
    (INF, 0.31, None),
    (-4.966, 0.254, (1.582, 30.2)),
    (3.027, 0.202, None),
    (7.36, 0.46, (1.544, 56)),
    (-75.978, 0.344, None),  # 10
    (-1.525, 0.739, (1.544, 56)),
    (-1.114, 0.015, None),
    (-23.377, 0.35, (1.584, 28.2)),
    (4.316, 0.015, None),
    (1.4, 0.936, (1.534, 55.9)),  # 15
    (1.254, 0.8, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.492, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.36346, 4.1304e-03, -6.6219e-02, 1.6506e-01, -2.6169e-01, 1.8034e-01, -4.6951e-02, 0.0, 0.0, 0.0),
    2: (16.403, -3.85e-02, -6.4812e-02, 1.6915e-01, -4.8694e-01, 5.7515e-01, -2.3934e-01, 0.0, 0.0, 0.0),
    4: (-90.0, -4.1833e-02, -8.9889e-03, -1.6227e-01, 3.8221e-01, -4.9347e-01, 2.4977e-01, 0.0, 0.0, 0.0),
    5: (-34.436, -4.5127e-01, 1.4679e+00, -3.8395e+00, 5.2968e+00, -3.7267e+00, 1.0461e+00, 0.0, 0.0, 0.0),
    7: (-21.115, -1.0407e-01, 3.3322e-01, -9.5536e-01, 4.8601e-01, 9.267e-01, -1.2876e+00, 4.5097e-01, 0.0, 0.0),
    8: (-62.376, -3.7467e-02, 1.2011e-01, -2.5312e-01, 2.5436e-01, -1.3998e-01, 4.0865e-02, -5.0597e-03, 0.0, 0.0),
    9: (-80.382, -1.1392e-01, 1.6824e-01, -3.737e-01, 3.9967e-01, -2.0758e-01, 5.3107e-02, -5.4585e-03, 0.0, 0.0),
    10: (90.0, -6.1223e-02, 1.9434e-01, -2.9352e-01, 2.3138e-01, -1.0457e-01, 2.4375e-02, -2.2164e-03, 0.0, 0.0),
    11: (-7.7963, -3.0012e-01, 4.9291e-01, -2.7384e-01, -3.8541e-02, 1.6195e-01, -1.172e-01, 4.3382e-02, -8.3621e-03, 6.628e-04),
    12: (-1.674, -4.8809e-02, -3.5951e-02, 1.6229e-01, -2.2628e-01, 1.7828e-01, -8.3604e-02, 2.3267e-02, -3.5537e-03, 2.2912e-04),
    13: (89.84, 2.2281e-01, -1.722e-01, 5.6855e-02, -6.0699e-03, -8.6199e-04, 1.593e-05, 1.003e-04, -1.9959e-05, 1.1744e-06),
    14: (-43.074, 2.3697e-01, -2.0605e-01, 8.7781e-02, -2.1434e-02, 2.897e-03, -1.6754e-04, -4.8907e-06, 1.112e-06, -3.97e-08),
    15: (-1.0046, -1.2297e-01, 2.4563e-02, 2.1898e-03, -4.3968e-03, 1.6101e-03, -2.979e-04, 3.0629e-05, -1.6685e-06, 3.7656e-08),
    16: (-3.1625, -6.8125e-02, 2.472e-02, -4.2867e-03, -7.092e-05, 1.582e-04, -2.8016e-05, 2.351e-06, -9.9367e-08, 1.7006e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10942335B2/embodiment-2")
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
