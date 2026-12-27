"""US10838173B2/embodiment-12: wide-angle lens, 7 elements, 3.35 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.35 / 1.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.228, None),  # 1: stop
    (2.225, 0.422, (1.545, 56.1)),
    (8.924, 0.05, None),
    (3.138, 0.23, (1.681, 18.7)),
    (2.292, 0.192, None),  # 5
    (5.21, 0.376, (1.544, 56)),
    (19.993, 0.194, None),
    (9.149, 0.447, (1.66, 20.4)),
    (8.509, 0.118, None),
    (-4.018, 0.694, (1.544, 56)),  # 10
    (-1.213, 0.05, None),
    (5.517, 0.35, (1.681, 18.7)),
    (2.431, 0.308, None),
    (1.34, 0.36, (1.544, 56)),
    (0.87, 0.55, None),  # 15
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.075984, -1.0639e-02, 1.3143e-01, -8.6104e-01, 3.3857e+00, -8.2017e+00, 1.2298e+01, -1.1095e+01, 5.4997e+00, -1.1504e+00),
    3: (-65.426, -1.0946e-01, 4.005e-01, -1.3209e+00, 3.9208e+00, -8.994e+00, 1.3888e+01, -1.3378e+01, 7.2204e+00, -1.6607e+00),
    4: (-82.898, 1.0504e-01, -6.5087e-01, 2.0928e+00, -4.5952e+00, 6.2421e+00, -4.7811e+00, 1.4127e+00, 5.2289e-01, -3.6618e-01),
    5: (-30.949, 1.5961e-01, -6.095e-01, 1.0756e+00, -5.8789e-01, -3.2003e+00, 9.4743e+00, -1.2004e+01, 7.7971e+00, -2.0935e+00),
    6: (-30.63, -2.286e-02, 3.7289e-02, -3.582e-01, 1.9118e-01, 1.8988e+00, -6.6019e+00, 9.4434e+00, -6.1578e+00, 1.5069e+00),
    7: (-90.0, -7.2766e-02, -1.2002e-01, 7.4087e-01, -2.9626e+00, 7.0051e+00, -1.0617e+01, 9.8948e+00, -5.0659e+00, 1.0773e+00),
    8: (-90.0, -1.4052e-01, -7.419e-02, 5.3315e-01, -2.9372e+00, 8.4171e+00, -1.3968e+01, 1.3406e+01, -6.9153e+00, 1.4851e+00),
    9: (-85.913, -1.2752e-01, 1.6059e-01, -6.4759e-02, -6.5426e-01, 1.4492e+00, -1.4976e+00, 8.78e-01, -2.8391e-01, 3.9628e-02),
    10: (-0.20391, -1.1733e-01, 4.212e-01, -3.6115e-01, -5.3529e-01, 1.3972e+00, -1.2766e+00, 6.0908e-01, -1.5258e-01, 1.5919e-02),
    11: (-1.2885, 1.6206e-01, -5.4847e-01, 1.2081e+00, -1.839e+00, 1.8602e+00, -1.214e+00, 4.942e-01, -1.1355e-01, 1.1155e-02),
    12: (5.2246, 1.9722e-01, -5.9384e-01, 8.0929e-01, -8.0005e-01, 5.3152e-01, -2.2087e-01, 4.9993e-02, -4.3765e-03, -6.8776e-05),
    13: (-2.9714, 5.9228e-02, -2.512e-01, 2.5153e-01, -1.5724e-01, 6.5665e-02, -1.8253e-02, 3.2382e-03, -3.2971e-04, 1.4544e-05),
    14: (-4.8668, -2.9028e-01, 6.3726e-02, 1.0286e-02, 5.2096e-03, -8.3431e-03, 3.075e-03, -5.3706e-04, 4.6705e-05, -1.6313e-06),
    15: (-2.9926, -2.6422e-01, 1.6979e-01, -8.32e-02, 3.0575e-02, -7.961e-03, 1.3832e-03, -1.4908e-04, 8.7391e-06, -2.018e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838173B2/embodiment-12")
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
