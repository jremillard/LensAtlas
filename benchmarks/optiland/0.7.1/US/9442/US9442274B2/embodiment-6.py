"""US9442274B2/embodiment-6: miniature camera lens, 6 elements, 4.06 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.06 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.904, 0.424, (1.544, 55.9)),
    (-14.715, 0.15, None),
    (3.32, 0.22, (1.634, 23.8)),
    (1.56, 0.49, None),  # 5
    (-14.858, 0.278, (1.535, 55.7)),
    (-4.051, 0.413, None),
    (-1.257, 0.408, (1.544, 55.9)),
    (-1.428, 0.15, None),
    (-7.003, 0.28, (1.634, 23.8)),  # 10
    (-37.57, 0.05, None),
    (1.283, 0.8, (1.544, 55.9)),
    (1.343, 0.6, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.766, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.8638, -2.2933e-02, -1.3139e-03, -7.6714e-02, 7.9011e-02, -3.8137e-02, -4.9329e-02, 0.0),
    3: (-1.0, -3.9836e-03, -1.193e-02, 1.7094e-02, -1.2705e-01, 1.1507e-01, -7.1093e-02, -6.7115e-03),
    4: (-1.0, -1.3209e-01, 1.4218e-01, 1.2565e-02, -2.4296e-01, 2.1154e-01, -4.7547e-02, 0.0),
    5: (-4.3213, -2.7017e-02, 8.6301e-02, 5.9641e-02, -2.1701e-01, 1.7928e-01, -4.4335e-02, 6.0175e-03),
    6: (-1.0, -4.3767e-02, -1.3668e-01, 3.2481e-01, -5.9825e-01, 5.0766e-01, -1.2345e-01, 0.0),
    7: (1.0, 4.7553e-02, -1.4276e-01, 2.2573e-01, -3.0854e-01, 2.1923e-01, -6.0235e-02, 0.0),
    8: (-6.8589, -9.091e-02, 1.1968e-01, -3.6144e-02, 5.4138e-03, -1.2034e-03, 1.3788e-04, -9.2321e-04),
    9: (-1.3152, -5.4251e-02, 1.3023e-01, -1.5047e-01, 1.3158e-01, -5.7895e-02, 1.1883e-02, 5.3007e-06),
    10: (-20.0, 4.9547e-02, -3.002e-02, 7.8411e-03, -1.2838e-03, 5.0352e-05, 9.2507e-06, 0.0),
    11: (1.8346, 1.031e-02, -1.6957e-02, 8.4144e-03, -2.6774e-03, 5.952e-04, -8.5356e-05, 2.6671e-08),
    12: (-5.3342, -5.065e-02, -1.5981e-02, 1.188e-02, -2.5261e-03, 2.4133e-04, -9.0649e-08, 1.4623e-07),
    13: (-3.7961, -5.672e-02, 8.6463e-03, -6.8994e-04, -9.5812e-05, 2.9114e-05, -3.0641e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442274B2/embodiment-6")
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
