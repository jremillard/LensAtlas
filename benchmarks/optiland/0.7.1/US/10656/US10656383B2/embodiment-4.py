"""US10656383B2/embodiment-4: wide-angle lens, 6 elements, 2.78 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.78 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.955, 0.381, (1.584, 28.2)),  # 1
    (-3.848, 0.03, None),
    (1.575, 0.335, (1.634, 23.8)),
    (1.536, 0.256, None),
    (INF, 0.074, None),  # 5: stop
    (8.108, 0.802, (1.544, 56)),
    (-1.907, 0.184, None),
    (-2.616, 0.377, (1.634, 23.8)),
    (16.985, 0.169, None),
    (25.857, 1.237, (1.544, 56)),  # 10
    (-0.647, 0.034, None),
    (-576.031, 0.539, (1.544, 56)),
    (0.647, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.275, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-34.7, 1.1654e-01, -8.3571e-02, 5.71e-02, -2.3403e-02, 5.2354e-03, -5.0977e-04, 0.0),
    2: (-69.796, 9.4912e-02, -7.7272e-02, 8.2441e-02, -5.3583e-02, 1.6955e-02, -2.0899e-03, 0.0),
    3: (-1.0479, -4.1238e-02, -1.5962e-01, 4.3579e-01, -5.8996e-01, 3.7879e-01, -8.1921e-02, 0.0),
    4: (-2.1112, -1.1884e-01, 4.7745e-01, -1.7508e+00, 4.8233e+00, -7.176e+00, 4.5798e+00, 0.0),
    6: (67.23, -5.9095e-02, 2.492e-01, -1.3937e+00, 3.3901e+00, -4.4306e+00, 2.2079e+00, 0.0),
    7: (-0.022307, -1.7569e-01, -2.8477e-01, 1.3417e+00, -2.9665e+00, 3.4707e+00, -2.1183e+00, 5.0876e-01),
    8: (3.381, -3.8977e-01, 1.2779e-01, 2.1948e-01, -4.4977e-01, 5.9313e-01, -3.1953e-01, 5.4226e-02),
    9: (75.819, -2.6378e-01, 2.8497e-01, -3.2883e-01, 2.7157e-01, -1.2629e-01, 3.4686e-02, -4.7403e-03),
    10: (-90.0, -8.7487e-02, 1.6889e-01, -2.2295e-01, 1.5554e-01, -5.6734e-02, 1.0532e-02, -7.9444e-04),
    11: (-3.7746, -1.6322e-01, 2.0326e-01, -1.6445e-01, 8.2126e-02, -2.3414e-02, 3.6206e-03, -2.4011e-04),
    12: (-90.0, 3.662e-02, -5.2839e-02, 7.8507e-03, 7.3382e-03, -3.5461e-03, 5.9556e-04, -3.5341e-05),
    13: (-5.3845, -1.125e-02, -7.5004e-03, 3.1407e-03, -5.5668e-04, 4.6957e-05, -1.5003e-06, -6.476e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656383B2/embodiment-4")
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
