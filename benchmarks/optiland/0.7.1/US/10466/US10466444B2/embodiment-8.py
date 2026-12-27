"""US10466444B2/embodiment-8: miniature camera lens, 6 elements, 6.75 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.75 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.083, 1.538, (1.544, 55.9)),  # 1
    (-10.165, 0.06, None),
    (-57.64, 0.22, (1.584, 28.2)),
    (5.564, 0.192, None),
    (INF, -0.132, None),  # 5: stop
    (5.676, 0.377, (1.544, 55.9)),
    (6.148, 0.089, None),
    (5.896, 0.547, (1.614, 26)),
    (2.297, 1.434, None),
    (-9.168, 0.26, (1.584, 28.2)),  # 10
    (-14.204, 0.079, None),
    (-4.558, 0.766, (1.66, 20.4)),
    (-5.017, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.58, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.11271, 9.6864e-06, -2.221e-03, 1.7494e-03, -6.7044e-04, 6.0636e-05, 0.0, 0.0),
    2: (7.3522, -8.7774e-02, 1.8822e-01, -1.3275e-01, 4.2923e-02, -5.1683e-03, 0.0, 0.0),
    3: (27.567, -1.7982e-01, 2.7907e-01, -1.4248e-01, 2.5651e-02, 1.2729e-03, 0.0, 0.0),
    4: (3.9566, 1.6228e-01, -7.923e-01, 1.3022e+00, -8.6463e-01, 2.1053e-01, 0.0, 0.0),
    6: (13.58, 3.5941e-01, -1.1298e+00, 1.6457e+00, -1.0796e+00, 2.5657e-01, 0.0, 0.0),
    7: (-99.0, -1.2565e-02, 4.0995e-02, 4.4515e-02, -1.6856e-01, 8.3367e-02, 0.0, 0.0),
    8: (23.819, -2.2007e-01, 3.3569e-01, -3.5016e-01, 1.1839e-01, 2.6675e-02, -1.3185e-02, 0.0),
    9: (2.9876, -1.0139e-01, 2.2255e-01, -4.9944e-01, 6.7584e-01, -4.7274e-01, 1.3159e-01, 0.0),
    10: (-99.0, -4.3649e-02, -5.08e-01, 7.4229e-01, -8.9621e-01, 9.3651e-01, -6.328e-01, 1.7309e-01),
    11: (0.0, 6.7345e-01, -1.4871e+00, 1.5684e+00, -1.0782e+00, 4.8181e-01, -1.3021e-01, 1.6122e-02),
    12: (-38.222, 5.4798e-01, -8.3424e-01, 6.6916e-01, -3.1804e-01, 8.7687e-02, -1.2897e-02, 7.8475e-04),
    13: (-2.0282, 6.5914e-03, -6.6964e-02, 8.8512e-02, -4.8635e-02, 1.3263e-02, -1.8506e-03, 1.0974e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466444B2/embodiment-8")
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
