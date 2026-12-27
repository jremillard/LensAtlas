"""US10656383B2/embodiment-1: wide-angle lens, 6 elements, 2.73 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.73 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.954, 0.343, (1.545, 56)),  # 1
    (-2.277, 0.03, None),
    (1.62, 0.286, (1.584, 28.2)),
    (1.448, 0.248, None),
    (INF, 0.093, None),  # 5: stop
    (9.061, 0.735, (1.544, 55.9)),
    (-1.854, 0.249, None),
    (-2.344, 0.28, (1.66, 20.4)),
    (-12.197, 0.325, None),
    (-4.568, 0.837, (1.544, 55.9)),  # 10
    (-0.838, 0.03, None),
    (3.915, 0.68, (1.544, 55.9)),
    (0.798, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.202, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-27.773, 1.1654e-01, -8.3571e-02, 5.71e-02, -2.3403e-02, 5.2354e-03, -5.0977e-04, 0.0),
    2: (-51.205, 9.4912e-02, -7.7272e-02, 8.2441e-02, -5.3583e-02, 1.6955e-02, -2.0899e-03, 0.0),
    3: (-1.3031, 9.9764e-02, -7.1587e-01, 1.5791e+00, -2.044e+00, 1.3601e+00, -3.476e-01, 0.0),
    4: (-3.661, -1.8903e-01, 9.0413e-01, -3.1956e+00, 7.3047e+00, -9.3193e+00, 5.1606e+00, 0.0),
    6: (43.226, -3.6408e-02, 4.3194e-02, -3.6047e-01, 9.1283e-01, -1.4503e+00, 8.5756e-01, 0.0),
    7: (-0.64021, -1.1232e-01, -2.7144e-01, 1.1168e+00, -2.7321e+00, 3.6644e+00, -2.6098e+00, 7.5698e-01),
    8: (2.5402, -2.99e-01, 7.7957e-02, 1.799e-01, -6.7326e-01, 1.1892e+00, -7.8016e-01, 1.73e-01),
    9: (13.303, -2.0158e-01, 1.7418e-01, -2.1774e-01, 2.0072e-01, -1.1762e-01, 5.514e-02, -1.247e-02),
    10: (3.3348, 1.3143e-02, -1.687e-02, 3.1928e-02, -4.8341e-02, 3.2475e-02, -9.1933e-03, 9.3023e-04),
    11: (-3.6897, -2.0034e-01, 2.2247e-01, -1.8878e-01, 1.2229e-01, -4.6454e-02, 9.1016e-03, -7.152e-04),
    12: (-2.5219, -1.0076e-01, 4.2101e-02, -1.1375e-02, 2.3476e-03, -3.7709e-04, 3.7517e-05, -1.5775e-06),
    13: (-4.5314, -4.8657e-02, 1.7978e-02, -4.8074e-03, 8.2551e-04, -8.6229e-05, 4.9223e-06, -1.1884e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656383B2/embodiment-1")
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
