"""US11106013B2/embodiment-3: miniature camera lens, 6 elements, 3.843 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.843 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.49, None),  # 1: stop
    (1.488, 0.79, (1.5209, 84.31)),
    (4.866, 0.096, None),
    (4.238, 0.23, (1.6614, 20.41)),
    (3.235, 0.282, None),  # 5
    (-238.69, 0.476, (1.5445, 55.99)),
    (-229.329, 0.101, None),
    (19.364, 0.319, (1.615, 25.92)),
    (6.766, 0.199, None),
    (5.076, 0.73, (1.5445, 55.99)),  # 10
    (-1.512, 0.139, None),
    (-5.297, 0.365, (1.5352, 56.09)),
    (1.235, 0.516, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.284, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2609, -2.5705e-03, 9.1178e-02, -2.6472e-01, 4.6252e-01, -4.4885e-01, 2.3049e-01, -4.8719e-02),
    3: (15.7741, -4.697e-02, -9.8658e-02, 3.8562e-01, -6.7442e-01, 6.2543e-01, -3.0242e-01, 5.5351e-02),
    4: (9.6249, -1.3054e-01, 6.1546e-02, 9.9465e-02, -2.4223e-01, 2.7334e-01, -1.6111e-01, 3.8577e-02),
    5: (9.3643, -1.2801e-01, 1.4915e-01, -4.3785e-01, 1.1821e+00, -1.848e+00, 1.4793e+00, -4.7929e-01),
    6: (-500.4531, -1.193e-01, 1.4597e-01, -7.5935e-01, 1.6613e+00, -2.0528e+00, 1.2984e+00, -3.1846e-01),
    7: (498.8896, -1.6453e-01, -1.1501e-01, 9.5554e-01, -2.7844e+00, 3.8207e+00, -2.5413e+00, 6.6444e-01),
    8: (-102.7092, -2.3767e-01, -7.9179e-03, 7.1741e-01, -1.778e+00, 2.0181e+00, -1.1043e+00, 2.2855e-01),
    9: (12.9947, -2.4858e-01, 1.6395e-01, -8.4132e-02, 2.8348e-02, 1.1944e-02, -1.3719e-02, 3.0265e-03),
    10: (-34.6658, 1.3676e-02, -8.2584e-02, 5.1216e-02, -3.3266e-02, 1.153e-02, -1.7684e-03, 1.7483e-04),
    11: (-9.9795, 9.9511e-02, -4.2765e-02, -6.1594e-03, 6.3629e-03, -1.4129e-03, 1.1683e-04, -1.9179e-06),
    12: (-1.8816, -1.4924e-01, 8.7806e-02, -2.5986e-02, 6.4947e-03, -1.391e-03, 1.8732e-04, -1.0801e-05),
    13: (-9.9602, -1.2137e-01, 6.7385e-02, -2.8087e-02, 7.3114e-03, -1.1409e-03, 1.0145e-04, -4.023e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106013B2/embodiment-3")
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
