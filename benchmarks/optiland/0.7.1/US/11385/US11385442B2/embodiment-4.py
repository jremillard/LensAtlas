"""US11385442B2/embodiment-4: wide-angle lens, 7 elements, 2.37 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.37 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.49, 0.2, (1.535, 56.3)),  # 1
    (3.519, 0.539, None),
    (-99.487, 0.58, (1.544, 55.9)),
    (10.8, 0.05, None),
    (INF, 0.05, None),  # 5: stop
    (1.404, 0.728, (1.544, 55.9)),
    (-3.55, 0.12, None),
    (5.387, 0.265, (1.71, 17.8)),
    (2.128, 0.336, None),
    (2.888, 0.198, (1.514, 56.8)),  # 10
    (2.854, 0.292, None),
    (-2.517, 0.634, (1.544, 55.9)),
    (-0.771, 0.167, None),
    (2.106, 0.356, (1.65, 21.5)),
    (0.859, 0.55, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-17.758, 1.5568e-01, -1.3548e-01, 2.4891e-02, -4.0331e-03, 1.0901e-02, -5.0645e-03, 6.4202e-04, 0.0),
    2: (-24.207, 2.8963e-01, -1.3935e-01, -6.8968e-02, 3.4266e-02, 1.252e-02, 0.0, 0.0, 0.0),
    3: (-1.1069, 2.0837e-02, 4.0542e-02, -1.7227e-01, 1.3706e-01, -2.8905e-02, 0.0, 0.0, 0.0),
    4: (-13.405, -3.3821e-01, 4.8904e-01, -6.2021e-01, 4.6836e-01, -1.4417e-01, 0.0, 0.0, 0.0),
    6: (-7.5364, -1.3109e-03, 4.5106e-02, -1.374e-01, 1.0734e-01, -2.633e-02, 0.0, 0.0, 0.0),
    7: (-4.7477, 1.4448e-01, -4.6206e-01, 5.0343e-01, -2.73e-01, 5.8998e-02, 0.0, 0.0, 0.0),
    8: (-1.0004, 1.0252e-01, -5.2714e-01, 6.8535e-01, -3.9788e-01, 1.0938e-01, -1.3697e-02, 0.0, 0.0),
    9: (1.1402, -2.3843e-02, -2.08e-01, 2.7295e-01, -1.5048e-01, 3.6969e-02, -5.693e-03, 0.0, 0.0),
    10: (-89.998, 6.4134e-02, -3.4488e-01, 3.3842e-01, -1.526e-01, 4.5812e-02, -8.7935e-03, 0.0, 0.0),
    11: (-32.746, -1.492e-01, 3.4829e-01, -7.9602e-01, 8.7488e-01, -4.825e-01, 1.3375e-01, -1.4814e-02, 0.0),
    12: (1.4376, -2.8089e-02, 2.9354e-01, -3.8615e-01, 2.3118e-01, 3.188e-02, -1.1233e-01, 5.2445e-02, -8.0973e-03),
    13: (-4.0997, -2.7424e-01, 6.052e-01, -1.0466e+00, 1.2193e+00, -8.2949e-01, 3.2522e-01, -6.8768e-02, 6.0829e-03),
    14: (-0.25471, 8.5762e-02, -3.3594e-01, 2.9214e-01, -1.4203e-01, 4.154e-02, -7.2553e-03, 6.9978e-04, -2.8822e-05),
    15: (-3.775, 9.56e-03, -9.6925e-02, 7.5269e-02, -2.9994e-02, 6.9647e-03, -9.5349e-04, 7.1511e-05, -2.2693e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11385442B2/embodiment-4")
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
