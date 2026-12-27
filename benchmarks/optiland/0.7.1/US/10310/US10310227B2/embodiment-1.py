"""US10310227B2/embodiment-1: miniature camera lens, 7 elements, 3.91 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.425, None),  # 1: stop
    (2.292, 0.518, (1.545, 56)),
    (8.9, 0.038, None),
    (2.043, 0.2, (1.66, 20.4)),
    (1.417, 0.197, None),  # 5
    (3.273, 0.577, (1.544, 55.9)),
    (-21.01, 0.0, None),
    (INF, 0.342, None),
    (-11.674, 0.234, (1.639, 23.5)),
    (-12.328, 0.411, None),  # 10
    (79.917, 0.738, (1.544, 55.9)),
    (-2.481, 0.096, None),
    (-931.104, 0.286, (1.66, 20.4)),
    (9.622, 0.535, None),
    (-6.551, 0.2, (1.544, 55.9)),  # 15
    (2.087, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.35854, 5.1575e-03, 6.4871e-03, -1.8683e-02, 2.5124e-02, -1.7631e-02, 7.2913e-03, -1.3189e-03, 0.0, 0.0),
    3: (-5.511, 2.1508e-02, 3.6297e-02, -1.064e-01, 1.461e-01, -1.0465e-01, 4.1241e-02, -7.4845e-03, 0.0, 0.0),
    4: (-0.4065, -1.2988e-01, 1.4636e-01, -2.5864e-01, 3.0583e-01, -2.125e-01, 7.7923e-02, -1.209e-02, 0.0, 0.0),
    5: (-0.60886, -1.537e-01, 1.5165e-01, -2.2093e-01, 2.4133e-01, -1.6513e-01, 5.7886e-02, -7.623e-03, 0.0, 0.0),
    6: (-6.6255, 2.752e-02, 3.163e-02, -6.1695e-02, 8.6184e-02, -6.8464e-02, 2.8728e-02, -5.0267e-03, 0.0, 0.0),
    7: (-57.411, -3.6842e-02, -3.8725e-03, 2.6461e-02, -4.5138e-02, 3.8545e-02, -1.4377e-02, 1.3712e-03, 0.0, 0.0),
    9: (-6.0793, -1.7133e-01, 4.0713e-02, -5.4218e-02, 2.4187e-02, 3.5417e-02, -4.277e-02, 1.2647e-02, 0.0, 0.0),
    10: (0.00000000000000068287, -1.5923e-01, 3.0777e-02, -3.9133e-02, 2.9677e-02, 1.1181e-02, -2.5737e-02, 1.1199e-02, -1.3546e-03, 0.0),
    11: (-46.232, -5.4638e-02, 2.2268e-01, -9.4218e-01, 2.0805e+00, -2.9275e+00, 2.6262e+00, -1.455e+00, 4.535e-01, -6.1259e-02),
    12: (-10.249, 3.6768e-02, -9.9855e-02, 1.0511e-01, -1.8564e-01, 2.3025e-01, -1.6963e-01, 7.3047e-02, -1.7228e-02, 1.7214e-03),
    13: (-36.614, 3.2198e-02, -1.3552e-01, 6.1593e-02, -3.9506e-02, 4.6467e-02, -2.986e-02, 9.344e-03, -1.389e-03, 7.8685e-05),
    14: (-5.5111, -1.3264e-02, -5.5699e-02, -6.6244e-03, 3.3592e-02, -1.8867e-02, 4.9872e-03, -6.9497e-04, 4.8771e-05, -1.3448e-06),
    15: (-89.973, -3.1622e-01, 2.8626e-01, -2.558e-01, 1.6749e-01, -7.0867e-02, 1.8942e-02, -3.0816e-03, 2.7755e-04, -1.0581e-05),
    16: (-19.377, -9.7877e-02, 4.417e-02, -1.3858e-02, 3.1863e-03, -5.7622e-04, 7.6899e-05, -6.741e-06, 3.4469e-07, -8.2312e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310227B2/embodiment-1")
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
