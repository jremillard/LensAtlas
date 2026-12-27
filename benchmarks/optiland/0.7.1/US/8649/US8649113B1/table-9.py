"""US8649113B1/table-9: miniature camera lens, 5 elements, 1.77 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.77 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.865, 0.22, (1.722, 29.2)),  # 1
    (1.5, 0.114, None),
    (INF, -0.058, None),  # 3: stop
    (1.161, 0.402, (1.544, 55.9)),
    (-5.362, 0.233, None),  # 5
    (-2.576, 0.22, (1.64, 23.3)),
    (3.555, 0.075, None),
    (-2.865, 0.58, (1.544, 55.9)),
    (-0.553, 0.03, None),
    (1.011, 0.362, (1.535, 56.3)),  # 10
    (0.462, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.169, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0222, 5.1907e-03, 3.9131e-01, -1.8086e+00, 4.5104e+00, -3.8141e+00, 0.0, 0.0),
    2: (-1.968, 9.5066e-02, -4.1732e-01, 9.432e+00, -4.1262e+01, 9.9756e+01, 0.0, 0.0),
    4: (-3.3757, 9.8436e-02, -5.9664e-01, 3.0059e+00, -4.1252e+00, 0.0, 0.0, 0.0),
    5: (-28.01, -7.748e-01, 4.7749e-01, -7.1787e+00, 1.4131e+01, 0.0, 0.0, 0.0),
    6: (-22.07, -2.1094e+00, 1.9799e+00, -2.0062e+01, 9.4028e+01, -1.1524e+02, 0.0, 0.0),
    7: (-24.398, -9.0742e-01, 1.0296e+00, -4.7261e-01, 0.0, 0.0, 0.0, 0.0),
    8: (11.451, 4.1631e-01, -1.8991e+00, 7.5847e+00, -2.0738e+01, 3.7869e+01, -3.8675e+01, 1.6961e+01),
    9: (-2.0144, -3.3929e-01, -1.2574e-01, 1.3717e+00, -1.9373e+00, 9.121e-01, 3.919e+00, -3.6682e+00),
    10: (-2.2187, -9.3793e-01, 1.5733e+00, -1.8471e+00, 1.4946e+00, -7.7896e-01, 2.3373e-01, -3.0512e-02),
    11: (-3.12, -5.5265e-01, 8.8762e-01, -1.0322e+00, 7.6568e-01, -3.5011e-01, 8.8585e-02, -9.4217e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-9")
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
