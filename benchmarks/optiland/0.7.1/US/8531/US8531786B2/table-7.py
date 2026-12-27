"""US8531786B2/table-7: miniature camera lens, 5 elements, 2.93 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.93 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.72304, 0.759, (1.544, 55.9)),  # 1
    (-2.30766, -0.057, None),
    (INF, 0.153, None),  # 3: stop
    (5.4325, 0.245, (1.65, 21.4)),
    (1.95638, 0.361, None),  # 5
    (-5.3175, 0.307, (1.634, 23.8)),
    (-24.2718, 0.122, None),
    (-4.626, 0.773, (1.544, 55.9)),
    (-0.7042, 0.214, None),
    (11.2161, 0.332, (1.53, 55.8)),  # 10
    (0.7251, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-31.6677, 1.24548e-01, -2.83818e-01, 2.40834e-01, -1.88144e-01, 4.86402e-02, -2.53314e-02),
    2: (-14.4139, -8.33728e-02, -1.39288e-01, 1.32753e-01, 6.48137e-03, -8.08674e-02, 9.99028e-03),
    4: (-5.22091, -6.61497e-03, -1.32288e-01, 8.99122e-02, -3.10314e-01, 8.27201e-01, -3.883e-01),
    5: (-7.75072, -2.73383e-02, -5.16571e-02, -7.20615e-03, -2.67737e-01, 3.71524e-01, -1.46766e-01),
    6: (-1.0, -2.6939e-01, -1.37821e-01, 3.97675e-01, -3.01206e-01, 1.69579e-01, -7.70694e-05),
    7: (-1.0, -1.48112e-01, -7.5065e-02, 1.53121e-01, -4.98822e-02, 5.17079e-02, -8.50233e-03),
    8: (7.83609, 5.89445e-02, 6.307e-02, -2.2074e-01, 2.99179e-01, -1.73208e-01, 3.72027e-02),
    9: (-3.37338, -1.52098e-01, 1.78676e-01, -1.15286e-01, 6.81369e-02, -1.71032e-02, 3.76144e-04),
    10: (-1.0, -7.41607e-02, -5.00992e-02, 4.27537e-02, -6.38496e-03, -2.34084e-03, 5.86079e-04),
    11: (-5.14236, -9.32363e-02, 3.20367e-02, -1.14222e-02, 2.55215e-03, -3.45562e-04, 1.2906e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8531786B2/table-7")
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
