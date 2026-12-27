"""US11619804B2/embodiment-7: miniature camera lens, 6 elements, 2.94 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.94 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.743, 0.323, (1.544, 55.9)),  # 1
    (-7.739, -0.009, None),
    (INF, 0.132, None),  # 3: stop
    (1.693, 0.261, (1.66, 20.4)),
    (1.47, 0.181, None),  # 5
    (INF, 0.052, None),
    (6.099, 0.72, (1.544, 55.9)),
    (-2.104, 0.34, None),
    (-0.959, 0.32, (1.66, 20.4)),
    (-1.744, 0.05, None),  # 10
    (2.62, 0.527, (1.544, 55.9)),
    (-4.057, 0.111, None),
    (1.159, 0.37, (1.544, 55.9)),
    (0.702, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (20.76, -4.1436e-02, 6.5771e-02, -2.3032e-01, 4.0253e-01, -3.9406e-01, 1.439e-01, 0.0),
    2: (-12.693, -2.3352e-01, 6.3312e-01, -1.1293e+00, 1.1088e+00, -6.2914e-01, 1.7231e-01, 0.0),
    4: (-25.872, 1.5931e-01, -1.0007e+00, 3.0231e+00, -5.7181e+00, 5.7296e+00, -2.4774e+00, 0.0),
    5: (-6.3648, -1.1774e-01, 8.5513e-02, 4.8272e-03, -3.62e-01, 4.3471e-01, -1.6472e-01, 0.0),
    7: (-90.0, -3.116e-02, 6.8716e-02, -7.0323e-01, 1.9578e+00, -3.0766e+00, 2.4878e+00, -7.6749e-01),
    8: (-1.9967, -1.2317e-01, 4.8205e-02, -1.3099e-01, 1.6307e-03, 2.8862e-01, -3.1955e-01, 1.0858e-01),
    9: (-1.4583, -1.9987e-02, 4.2196e-01, -1.1488e+00, 1.9259e+00, -1.6876e+00, 7.3688e-01, -1.2956e-01),
    10: (-2.0303, -1.5176e-01, 3.6434e-01, -5.8394e-01, 7.0184e-01, -4.5169e-01, 1.4294e-01, -1.7811e-02),
    11: (-0.56672, 1.0873e-01, -1.3459e-01, 7.0373e-03, 3.5036e-02, -1.8925e-02, 3.6745e-03, -2.0879e-04),
    12: (-1.8519, 6.0108e-01, -6.2028e-01, 3.423e-01, -1.1689e-01, 2.4275e-02, -2.7848e-03, 1.3433e-04),
    13: (-3.0377, -1.5506e-01, -2.202e-02, 4.5007e-02, -1.5852e-02, 2.667e-03, -2.2793e-04, 8.0061e-06),
    14: (-3.1376, -1.3947e-01, 3.5917e-02, -1.6589e-03, -1.3834e-03, 3.8293e-04, -4.2602e-05, 1.7773e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11619804B2/embodiment-7")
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
