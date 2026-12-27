"""US10254515B1/embodiment-3: miniature camera lens, 7 elements, 3.892 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.892 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.308, 0.24, (1.6355, 23.97)),
    (1.503, 0.04, None),
    (1.797, 0.487, (1.5352, 56.09)),
    (14.967, 0.039, None),  # 5
    (8.753, 0.335, (1.5352, 56.09)),
    (-11.72, 0.226, None),
    (2.028, 0.263, (1.9229, 20.88)),
    (2.195, 1.224, None),
    (-3.875, 0.491, (1.5352, 56.09)),  # 10
    (-1.253, 0.03, None),
    (19.797, 0.675, (1.7725, 49.46)),
    (10.336, 0.05, None),
    (3.657, 0.3, (1.6613, 20.37)),
    (1.259, 0.51, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-15.882, -8.4922e-02, -1.9602e-03, 3.3348e-02, -2.4473e-02, 1.2045e-03, 6.4386e-03, -3.3285e-03),
    3: (-5.2816, -7.8103e-02, -1.9415e-02, 3.3585e-02, 3.6767e-03, -1.0308e-02, -7.6092e-03, -2.8489e-04),
    4: (0.12546, -1.4349e-01, 5.7035e-02, -3.4058e-03, -1.0982e-02, 6.235e-03, -3.8026e-03, -4.3082e-03),
    5: (-363.01, -7.5011e-02, 4.187e-02, -6.3682e-03, 1.3404e-03, -1.012e-02, -5.4656e-04, 2.0604e-03),
    6: (25.029, -2.4586e-02, 4.7224e-04, 2.7511e-03, -5.089e-03, -6.1312e-03, -2.0799e-03, 1.9155e-04),
    7: (0.0, -3.1396e-02, 3.7403e-02, -1.0342e-02, -2.9436e-03, -1.9762e-03, -2.084e-03, -2.5661e-04),
    8: (0.25918, -1.1794e-01, 2.7672e-02, -1.1204e-02, 7.4112e-03, -2.4765e-03, 3.1028e-05, -4.4597e-04),
    9: (0.09828, -9.1193e-02, 3.5558e-03, 1.7457e-03, 2.2996e-03, -4.2959e-04, -7.4786e-04, -1.1887e-04),
    10: (5.1058, 1.3746e-02, 1.8543e-02, -5.5013e-03, -4.0582e-04, -2.7795e-07, 3.9329e-05, -5.7786e-06),
    11: (-3.727, -3.1171e-02, 3.5025e-02, -4.1806e-03, -6.5298e-04, 2.8309e-06, -1.9197e-06, 7.5078e-06),
    12: (57.185, -1.9873e-02, 2.6004e-03, 2.5926e-04, 1.6123e-05, -3.3435e-05, 3.6031e-06, -5.4091e-08),
    13: (4.9823, -1.2921e-02, -3.185e-03, 1.011e-04, -2.1637e-05, 3.7341e-06, -9.0214e-07, 1.3657e-07),
    14: (-7.3736, -3.6163e-02, -1.1829e-03, 2.54e-04, 6.2673e-07, -2.3355e-06, 8.794e-08, 4.9451e-08),
    15: (-4.4526, -3.9235e-02, 5.5825e-03, -3.2739e-04, 9.1428e-07, 9.612e-07, -2.8394e-08, -8.7668e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10254515B1/embodiment-3")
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
