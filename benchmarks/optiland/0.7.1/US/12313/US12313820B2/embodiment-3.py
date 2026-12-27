"""US12313820B2/embodiment-3: wide-angle lens, 6 elements, 2.086 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.086 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.9, None),  # 1: stop
    (-17.693, 0.39, (1.5352, 56.09)),
    (3.241, 0.96, None),
    (2.252, 0.324, (1.614, 26)),
    (3.334, 0.276, None),  # 5
    (4.915, 0.53, (1.5352, 56.09)),
    (-2.183, 0.254, None),
    (-1031.142, 0.28, (1.6713, 19.24)),
    (4.629, 0.162, None),
    (-13.387, 1.095, (1.5352, 56.09)),  # 10
    (-0.768, 0.332, None),
    (4.522, 0.28, (1.6067, 27.29)),
    (0.794, 0.467, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.44, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 1.4147e-01, -8.7316e-02, 4.7605e-02, -1.9348e-02, 5.648e-03, -1.1407e-03, 1.5128e-04, -1.1787e-05, 4.0396e-07),
    3: (0.0, 1.6886e-01, -6.8516e-02, -3.1707e-02, 9.8065e-02, -9.3729e-02, 4.5862e-02, -1.234e-02, 1.7475e-03, -1.0237e-04),
    4: (0.0, -1.1044e-01, -9.5302e-02, -1.0199e-01, 1.8562e-02, 1.0778e+00, -2.2105e+00, 2.2554e+00, -1.3207e+00, 3.4869e-01),
    5: (0.0, -4.3208e-02, -1.6307e-01, 5.8303e-01, -4.8207e+00, 3.7764e+01, -1.4892e+02, 3.2472e+02, -3.7174e+02, 1.7533e+02),
    6: (0.0, -6.6213e-03, -5.1827e-01, 9.3216e+00, -1.0468e+02, 7.1174e+02, -3.0019e+03, 7.6401e+03, -1.0738e+04, 6.3891e+03),
    7: (0.0, -2.3666e-01, -5.8591e-02, 1.0309e+00, -1.0298e+01, 5.1483e+01, -1.5411e+02, 2.7408e+02, -2.6831e+02, 1.1048e+02),
    8: (0.0, -4.8849e-01, 5.5104e-01, -2.8953e+00, 1.0163e+01, -2.3346e+01, 3.3286e+01, -2.5421e+01, 6.557e+00, 1.4181e+00),
    9: (0.0, -3.184e-01, 5.0271e-01, -1.3376e+00, 3.0668e+00, -4.7449e+00, 4.7804e+00, -2.9941e+00, 1.0561e+00, -1.5983e-01),
    10: (0.0, -1.0163e-01, 2.837e-01, -7.2406e-01, 1.4095e+00, -1.8414e+00, 1.5319e+00, -7.88e-01, 2.3035e-01, -2.9244e-02),
    11: (-1.0, 4.2389e-01, -7.3578e-01, 1.0579e+00, -1.1336e+00, 8.5496e-01, -4.1723e-01, 1.2044e-01, -1.791e-02, 9.7948e-04),
    12: (-30.0, -6.0413e-02, -3.4283e-02, 4.6691e-02, -2.294e-02, 6.3001e-03, -1.0312e-03, 9.933e-05, -5.1602e-06, 1.1007e-07),
    13: (-4.4813, -7.1462e-02, 2.3494e-02, -4.5525e-03, 3.2446e-04, 4.6114e-05, -1.3224e-05, 1.329e-06, -6.25e-08, 1.0949e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12313820B2/embodiment-3")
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
