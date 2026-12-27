"""US11619803B2/example-7: miniature camera lens, 9 elements, 5.62 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.62 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.522, 0.673, (1.5443, 55.9)),  # 1: stop
    (19.459, 0.087, None),
    (4.268, 0.258, (1.6707, 19.2)),
    (2.891, 0.335, None),
    (23.76, 0.239, (1.6707, 19.2)),  # 5
    (17.727, 0.232, None),
    (43.426, 0.447, (1.5443, 55.9)),
    (-37.32, 0.052, None),
    (-19.832, 0.298, (1.5443, 55.9)),
    (-157.351, 0.281, None),  # 10
    (12.522, 0.542, (1.5443, 55.9)),
    (-15.626, 0.359, None),
    (-3.098, 0.304, (1.6707, 19.2)),
    (-2.766, 0.029, None),
    (4.911, 0.538, (1.5443, 55.9)),  # 15
    (9.81, 0.583, None),
    (-80.62, 0.6, (1.5443, 55.9)),
    (2.535, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.696, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2667, 9.264e-06, -1.923e-04, 6.247e-04, -5.346e-04, 2.242e-04, -8.682e-06, -1.263e-05),
    2: (0.0, -1.775e-02, 2.262e-02, -1.415e-02, 4.962e-03, -7.481e-04, -4.293e-05, 1.552e-05),
    3: (-19.1, -2.233e-02, 2.358e-02, -1.368e-02, 4.926e-03, -9.059e-04, 1.79e-04, -2.916e-05),
    4: (-11.67, 2.017e-02, -1.44e-02, 1.179e-02, -5.609e-03, 1.88e-03, -4.125e-04, 2.287e-04),
    5: (0.0, -4.592e-03, -1.464e-03, 9.476e-05, 4.595e-05, 2.649e-05, 1.024e-04, 2.457e-05),
    6: (0.0, -3.933e-03, -3.531e-04, 5.162e-04, 2.531e-04, 8.08e-05, 1.135e-05, -5.714e-06),
    7: (0.0, -2.029e-02, -9.821e-03, -1.56e-07, -5.334e-04, 2.655e-04, 1.363e-04, 4.184e-06),
    8: (0.0, -5.746e-03, -1.21e-02, -1.551e-03, 1.947e-04, 1.879e-04, 8.057e-05, -7.215e-05),
    9: (0.0, -1.547e-02, -2.387e-03, 1.665e-03, 1.115e-04, 5.112e-05, 1.175e-07, -2.914e-05),
    10: (0.0, -4.704e-02, 2.004e-04, 1.582e-03, 4.968e-04, 5.461e-05, -3.719e-05, 5.99e-06),
    11: (0.0, -3.937e-02, -2.606e-05, -2.581e-03, -7.517e-06, 3.183e-04, 4.157e-05, -1.706e-05),
    12: (0.0, -5.071e-02, 1.065e-02, -2.09e-03, -1.28e-03, 1.128e-03, -2.688e-04, 2.116e-05),
    13: (0.6915, -1.32e-02, 2.12e-02, -1.22e-02, 4.167e-03, -6.779e-04, 2.944e-05, 2.267e-06),
    14: (-4.818, -1.64e-02, 1.53e-02, -8.588e-03, 2.347e-03, -3.049e-04, 1.721e-05, -3.562e-07),
    15: (0.0, -1.634e-02, -5.712e-04, -1.181e-03, 3.331e-04, -5.57e-05, 5.42e-06, -2.145e-07),
    16: (0.0, -4.474e-03, -7.343e-04, -5.448e-04, 1.124e-04, -8.026e-06, -2.252e-08, 2.51e-08),
    17: (0.0, -6.849e-02, 1.529e-02, -1.782e-03, 1.446e-04, -8.474e-06, 3.137e-07, -5.282e-09),
    18: (-5.903, -4.457e-02, 1.156e-02, -2.089e-03, 2.372e-04, -1.594e-05, 5.788e-07, -8.726e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11619803B2/example-7")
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
