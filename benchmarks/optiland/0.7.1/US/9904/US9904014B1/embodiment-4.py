"""US9904014B1/embodiment-4: miniature camera lens, 7 elements, 2.595 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.595 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (321.4308977, 21.0, (1.497, 81.56)),  # 1
    (30.47428025, 30.268, None),
    (90.26309328, 9.538, (2.001, 29.13)),
    (9.395277256, 9.062, None),
    (-34.70439931, 21.0, (2.002, 19.32)),  # 5
    (-21.31088764, 14.232, None),
    (INF, 0.548, None),  # 7: stop
    (12.49869625, 2.689, (1.592, 67.02)),
    (-10.63133622, 0.2, None),
    (-15.28705691, 2.341, (1.661, 20.4)),  # 10
    (12.96928497, 0.555, None),
    (10.09155631, 4.122, (1.544, 55.96)),
    (-11.82446889, 0.535, None),
    (-9.909711633, 1.745, (1.661, 20.4)),
    (-14.60810155, 4.966, None),  # 15
    (INF, 1.0, (1.517, 64.2)),
    (INF, 1.017, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.8728647, 2.658863e-07, -2.359851e-11, 1.179863e-15, -1.12614e-20),
    2: (0.0, 4.156391e-06, 3.008587e-08, -2.178626e-11, 9.4462e-28),
    3: (0.0, 1.056273e-05, -1.365533e-08, 9.300297e-12, -5.247197e-16),
    4: (0.0, -1.509824e-04, 1.55834e-06, -4.951255e-09, -6.343405e-11),
    5: (0.0, -8.590287e-05, 4.245225e-07, -1.980683e-09, 5.400693e-12),
    6: (0.3002993, 1.177802e-05, 5.812455e-08, -2.49095e-10, 1.97996e-13),
    8: (-1.0, -3.637741e-05, -4.06519e-06, 1.210052e-07, -8.772488e-10),
    9: (0.0, 1.059277e-03, -2.037991e-05, 3.456524e-07, -2.91491e-09),
    10: (0.0, 9.369986e-04, -1.094731e-05, -6.735267e-08, 1.454e-10),
    11: (0.0, 2.446991e-05, 6.01149e-06, -2.294688e-07, 1.270803e-09),
    12: (0.0, -2.201359e-04, -1.61349e-06, 5.316143e-08, -8.749138e-10),
    13: (0.0, -1.43449e-04, -1.150827e-06, 6.257959e-08, -2.601915e-10),
    14: (0.0, 9.910535e-04, -5.846579e-06, -5.909459e-10, 1.232999e-09),
    15: (0.9997298, 1.224827e-03, 1.03657e-06, -2.60475e-07, 7.488591e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9904014B1/embodiment-4")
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
