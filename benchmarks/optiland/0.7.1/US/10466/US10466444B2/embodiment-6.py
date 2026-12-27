"""US10466444B2/embodiment-6: miniature camera lens, 6 elements, 7.5 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.5 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.809, None),  # 1: stop
    (2.086, 0.837, (1.545, 56.1)),
    (10.431, 0.04, None),
    (4.771, 0.22, (1.669, 19.5)),
    (2.372, 0.49, None),  # 5
    (INF, -0.46, None),
    (2.331, 0.632, (1.544, 56)),
    (5.269, 1.142, None),
    (40.883, 0.235, (1.566, 37.4)),
    (2.444, 0.366, None),  # 10
    (INF, 1.136, None),
    (-4.787, 0.611, (1.669, 19.5)),
    (-2.458, 0.066, None),
    (-1.928, 0.25, (1.544, 56)),
    (-3.68, 0.3, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.416, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.23308, -3.9067e-03, 2.5914e-03, -2.1298e-03, 1.4052e-04, 3.0102e-04, -1.1334e-04, 0.0),
    3: (16.059, 7.6803e-02, -3.7445e-02, -2.2869e-02, 3.7612e-02, -1.61e-02, 2.2996e-03, 0.0),
    4: (-98.925, 1.4844e-01, -1.5126e-01, 5.8588e-02, 6.2538e-03, -9.6311e-03, 1.7432e-03, 0.0),
    5: (-24.814, 1.8844e-01, -8.0331e-02, -1.3096e-01, 1.8577e-01, -8.4679e-02, 1.3368e-02, 0.0),
    7: (-12.821, 1.0616e-01, 1.261e-01, -3.4932e-01, 3.1873e-01, -1.3031e-01, 1.9906e-02, 0.0),
    8: (3.8538, -3.9212e-02, 3.8032e-02, -5.4617e-02, 4.2517e-02, -1.8562e-02, 3.249e-03, 0.0),
    9: (37.293, -2.9931e-01, 2.0859e-01, -2.4859e-01, 3.9958e-01, -4.6142e-01, 2.8403e-01, -6.8897e-02),
    10: (-10.061, -1.3797e-01, 1.6541e-01, -5.64e-02, 2.3208e-02, -1.3325e-02, 7.7415e-03, 9.1147e-04),
    12: (4.2771, -1.871e-02, 2.1137e-02, -1.1629e-01, 1.7306e-01, -1.2696e-01, 4.3907e-02, -5.6115e-03),
    13: (-0.12761, -6.1984e-02, 4.1996e-02, -2.4981e-02, 1.7077e-02, -1.111e-02, 3.2479e-03, -2.8914e-04),
    14: (-7.7797, -2.4084e-01, 3.4993e-01, -2.8396e-01, 1.3587e-01, -3.7238e-02, 5.4744e-03, -3.3744e-04),
    15: (-5.1371, -9.5946e-02, 2.0356e-01, -2.0411e-01, 1.0905e-01, -3.2742e-02, 5.2303e-03, -3.4437e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466444B2/embodiment-6")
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
