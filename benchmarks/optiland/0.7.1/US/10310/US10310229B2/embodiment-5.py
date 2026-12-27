"""US10310229B2/embodiment-5: miniature camera lens, 6 elements, 4.16 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.16 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.832, 0.248, (1.534, 55.9)),  # 1
    (1.73, 0.302, None),
    (INF, -0.22, None),  # 3: stop
    (1.451, 0.483, (1.544, 55.9)),
    (20.341, 0.065, None),  # 5
    (5.954, 0.277, (1.671, 19.3)),
    (2.588, 0.405, None),
    (-52.833, 0.43, (1.671, 19.3)),
    (-20.155, 0.49, None),
    (-26.077, 0.284, (1.639, 23.3)),  # 10
    (220.016, 0.229, None),
    (2.027, 0.698, (1.534, 55.9)),
    (1.403, 0.28, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.575, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3236, -5.1602e-02, -3.3182e-03, -4.1625e-02, 4.8369e-02, -1.5158e-02, 6.5256e-04, 0.0),
    2: (-4.1135, -8.0019e-02, -4.6764e-02, 6.6002e-02, 1.5062e-02, -3.3436e-02, 9.7645e-03, 0.0),
    4: (-1.2118, -2.8883e-02, 3.3726e-03, 4.2291e-02, 8.3803e-04, -1.0238e-02, -1.065e-02, 0.0),
    5: (20.0, -7.2354e-02, 1.4529e-01, -2.2747e-01, 1.9205e-01, -6.0767e-02, -1.8546e-02, 0.0),
    6: (0.83917, -1.1216e-01, 2.2875e-01, -1.9262e-01, 7.7032e-02, 3.9404e-02, -4.0853e-02, 0.0),
    7: (-12.916, 5.6662e-02, 6.0453e-02, 8.1492e-02, -1.7945e-01, 1.6967e-01, -2.5149e-02, 0.0),
    8: (-77.796, -6.9964e-02, -8.2241e-02, 3.6452e-01, -8.1995e-01, 1.0314e+00, -6.701e-01, 1.7293e-01),
    9: (20.0, -5.0941e-02, -8.5891e-02, 1.7567e-01, -1.9063e-01, 1.1406e-01, -2.6368e-02, 0.0),
    10: (-50.0, 5.4502e-02, -2.6759e-01, 5.2756e-01, -9.5235e-01, 9.37e-01, -4.7511e-01, 9.4873e-02),
    11: (-1.0, -1.4464e-01, 3.4386e-01, -5.3729e-01, 4.3324e-01, -1.9846e-01, 4.822e-02, -4.7596e-03),
    12: (-22.347, -1.9617e-01, 1.1783e-01, -3.768e-02, 6.8453e-03, -6.8294e-04, 3.3283e-05, -5.5807e-07),
    13: (-6.8084, -9.0504e-02, 3.6692e-02, -1.057e-02, 1.8733e-03, -1.8727e-04, 7.8053e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310229B2/embodiment-5")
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
