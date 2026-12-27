"""US9810880B2/embodiment-5: miniature camera lens, 6 elements, 3.38 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.38 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.302, None),  # 1: stop
    (1.365, 0.494, (1.544, 55.9)),
    (5.047, 0.03, None),
    (2.822, 0.21, (1.639, 23.5)),
    (1.673, 0.234, None),  # 5
    (INF, -0.063, None),
    (3.327, 0.315, (1.544, 55.9)),
    (6.073, 0.256, None),
    (4.03, 0.28, (1.639, 23.5)),
    (2.958, 0.313, None),  # 10
    (4.981, 0.602, (1.544, 55.9)),
    (-0.848, 0.087, None),
    (-1.631, 0.3, (1.544, 55.9)),
    (1.104, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.7065, 4.4365e-01, -7.4984e-01, 1.3235e+00, -1.7898e+00, 1.5e+00, -6.1242e-01, 0.0),
    3: (-36.219, -5.9759e-01, 2.8091e+00, -7.3371e+00, 1.1135e+01, -9.2266e+00, 3.1107e+00, 0.0),
    4: (-7.4297, -7.8525e-01, 3.6484e+00, -9.6355e+00, 1.5301e+01, -1.3192e+01, 4.63e+00, 0.0),
    5: (-6.7159, -1.6727e-01, 1.1497e+00, -2.8345e+00, 3.9327e+00, -2.155e+00, 2.8459e-02, 0.0),
    7: (-36.217, 2.4302e-02, -3.2089e-01, 1.9066e+00, -5.8389e+00, 8.2284e+00, -4.0011e+00, 0.0),
    8: (9.9616, -1.9589e-01, 6.961e-01, -2.3936e+00, 4.7377e+00, -5.3821e+00, 2.749e+00, 0.0),
    9: (8.5263, -4.4669e-01, 6.7274e-01, -1.039e+00, 9.6368e-01, -6.0424e-01, 1.0318e-01, 0.0),
    10: (-57.501, -2.0526e-01, 1.1234e-01, 1.644e-02, -1.1925e-01, 9.0525e-02, -2.1976e-02, 0.0),
    11: (-3.4942, -1.3677e-01, 2.9691e-01, -6.1498e-01, 6.7701e-01, -4.6067e-01, 1.6705e-01, -2.3683e-02),
    12: (-6.2664, 3.6247e-02, 8.2957e-02, -7.8669e-02, -4.5326e-03, 2.1472e-02, -7.089e-03, 7.1848e-04),
    13: (-21.132, -2.2606e-01, 1.8307e-01, -6.8512e-02, 1.5253e-02, -2.1561e-03, 1.9077e-04, -8.4505e-06),
    14: (-11.357, -1.6036e-01, 1.147e-01, -6.1987e-02, 2.0595e-02, -4.1691e-03, 4.786e-04, -2.3547e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9810880B2/embodiment-5")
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
